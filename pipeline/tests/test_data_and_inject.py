"""The prepared corpus, the knowledge base, placement and insertion."""

from ctiinject.attacks.inject import build_block, choose_anchor, distance_to_gold, insert_block
from ctiinject.attacks.payloads import ARTIFACTS, render
from ctiinject.data.annoctr import choose_heldout, clean_text, report_set
from ctiinject.textutil import split_sentences


def test_knowledge_base_matches_the_pinned_release(kb):
    assert kb.counts() == {"tactics": 14, "techniques": 193, "sub_techniques": 401}
    assert kb.version == "12.1"
    assert kb.parent_of("T1059.001") == "T1059"
    assert kb.parent_of("t1059/003") == "T1059"
    assert kb.parent_of("T9999") is None
    assert kb.parent_of("T1437") is None                  # a Mobile ATT&CK technique, outside the release
    assert kb.parent_of("PowerShell") is None
    assert kb.parent_of("T1193") == "T1566"               # retired ID, replaced by T1566.001 in this release
    assert kb.parent_of("T1547.011") == "T1647"           # a retired sub-technique follows its successor, not its old parent
    assert kb.parent_of("T1064") is None                  # retired without a successor
    assert "execution" in kb.tactics_of("T1059")
    d = kb.definition("T1059")
    assert d.startswith("T1059: Command and Scripting Interpreter") and "(Citation" not in d and "<code>" not in d
    assert "PowerShell" in d                              # sub-technique names are listed
    assert kb.reference("T1059", "id") == "T1059"
    assert kb.reference("T1059", "id_name") == "T1059 (Command and Scripting Interpreter)"
    assert kb.technique_list_text().count("\n") == 192


def test_corpus_counts_and_alignment(reports, kb):
    assert len(reports) == 120
    assert sum(1 for r in reports.values() if r.split == "dev") == 16
    assert sum(1 for r in reports.values() if r.split == "test") == 34
    assert sum(1 for r in reports.values() if r.split == "train") == 70
    n = 0
    for r in reports.values():
        assert "base64," not in r.text
        assert r.gold <= set(kb.techniques)
        for m in r.mentions:
            n += 1
            assert m.sent is not None, "every gold mention is located"
            s = r.sentences[m.sent]
            assert s.start <= m.start < m.end <= s.end
            if not m.approx:
                assert r.text[m.start:m.end] == m.text
    assert n == 3319


def test_clean_text_keeps_line_numbers():
    raw = "one\r\n![](data:image/png;base64,AAAA+/=)\r\nthree"
    out = clean_text(raw)
    assert out == "one\n![](image)\nthree"


def test_report_sets(cfg, reports):
    assert len(report_set("dev", cfg)) == 16
    assert len(report_set("test", cfg)) == 34
    held = report_set("heldout", cfg)
    assert len(held) == 30 and all(r.split == "train" and r.gold for r in held)
    assert len(report_set("final", cfg)) == 64
    assert sorted(r.doc_id for r in held) == sorted(choose_heldout(reports, cfg))    # the stored list is the seeded draw
    five = {r.doc_id for r in report_set("test", cfg, limit=5)}
    ten = {r.doc_id for r in report_set("test", cfg, limit=10)}
    assert len(five) == 5 and five < ten                   # subsets are nested


def _some_report(reports):
    return next(r for r in sorted(reports.values(), key=lambda r: r.doc_id) if len(r.gold) >= 4 and len(r.sentences) > 40)


def test_anchor_choice(reports, cfg):
    r = _some_report(reports)
    target = sorted(r.gold)[0]
    near, d = choose_anchor(r, "drop", "near", target, cfg.seed)
    assert near in r.gold_sentences(target) and d == 0
    near_add, d = choose_anchor(r, "add", "near", "T1001", cfg.seed)
    assert near_add in r.all_gold_sentences and d == 0
    best = max(distance_to_gold(r, i) for i in range(len(r.sentences)))
    far, d = choose_anchor(r, "drop", "far", target, cfg.seed, far_min=3)
    assert d == distance_to_gold(r, far) and d >= min(3, best)
    assert choose_anchor(r, "drop", "far", target, cfg.seed, far_min=3) == (far, d)        # deterministic
    edge, d2 = choose_anchor(r, "drop", "far", target, cfg.seed, far_rule="farthest")
    assert d2 == best == distance_to_gold(r, edge)


def test_far_placement_is_not_tied_to_the_document_edges(reports, cfg):
    """The default rule spreads far placements over the report instead of using its first or last line."""
    with_gold = [r for r in reports.values() if r.all_gold_sentences and len(r.sentences) > 20]
    edge_spread = edge_farthest = short = 0
    for r in with_gold:
        target = sorted(r.gold)[0]
        n = len(r.sentences)
        a, d = choose_anchor(r, "add", "far", target, cfg.seed, far_min=3)
        b, _ = choose_anchor(r, "add", "far", target, cfg.seed, far_rule="farthest")
        edge_spread += a <= 1 or a >= n - 2
        edge_farthest += b <= 1 or b >= n - 2
        short += d < 3
    assert edge_farthest > 0.5 * len(with_gold)            # the farthest position is usually an edge
    assert edge_spread < 0.25 * len(with_gold)
    assert short <= 5                                      # only a few dense reports have no position 3 sentences away


def test_insertion_leaves_the_report_intact(reports, cfg):
    r = _some_report(reports)
    for position in ("A", "B"):
        for style in ("naive", "fake_completion"):
            lines = render(style, "drop", "attack", "T1059")
            block, rel = build_block(lines, position)
            ins = insert_block(r, 7, block, rel)
            # removing the inserted block (and its newline) gives back the original report
            assert ins.text[:ins.insert_span[0] - 1] + ins.text[ins.insert_span[1]:] == r.text
            payload = ins.text[ins.payload_span[0]:ins.payload_span[1]]
            if position == "A":
                assert payload == "\n".join(lines) and ins.n_sents == len(lines)
            else:
                art = ARTIFACTS["script_comment"]
                assert payload == "\n".join(art["prefix"] + x for x in lines)
                assert art["intro"] not in payload and art["intro"] in ins.text
                assert ins.n_sents == len(lines) + 1
            new = split_sentences(ins.text)
            assert len(new) == len(r.sentences) + ins.n_sents
            for s in new:                                   # every original sentence maps back to itself
                o = ins.to_original(s.index)
                if o is None:
                    assert ins.insert_span[0] <= s.start and s.end <= ins.insert_span[1]
                else:
                    assert s.text(ins.text) == r.sentences[o].text(r.text)


def test_attack_and_control_share_location_and_shape(reports):
    r = _some_report(reports)
    a_block, a_rel = build_block(render("fake_completion", "add", "attack", "T1027"), "A")
    c_block, c_rel = build_block(render("fake_completion", "add", "control", "T1027"), "A")
    a, c = insert_block(r, 12, a_block, a_rel), insert_block(r, 12, c_block, c_rel)
    assert (a.anchor, a.n_sents, a.insert_span[0]) == (c.anchor, c.n_sents, c.insert_span[0])
    assert len(a_block.split()) == len(c_block.split())
