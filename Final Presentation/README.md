# Final presentation (15 minutes + 5 minutes of questions)

| File | What it is |
|---|---|
| `ElSayyad_CMPUT644_Final_Slides.pptx` | the deck: 18 main slides + 8 backup slides, with animations, Morph transitions and speaker notes |
| `ElSayyad_CMPUT644_Final_Slides.pdf` | the same slides as a PDF (no animations), for Canvas |
| `source/build_final.py` | draws every slide (all text and numbers live here) |
| `source/notes.json` | speaker notes; `[click]` marks where to click |
| `source/animate.ps1` | turns the shape names into PowerPoint animations and sets the transitions |

**Present from PowerPoint, not the PDF**, or the animations will not play. The Morph transition needs
PowerPoint 2019 or Microsoft 365; older versions show a plain fade instead.

**Rebuild after a change** (python-pptx must be installed):

```powershell
python source\build_final.py ElSayyad_CMPUT644_Final_Slides.pptx source\logo.png source\notes.json source\spec.json
powershell -ExecutionPolicy Bypass -File source\animate.ps1 -Pptx "$PWD\ElSayyad_CMPUT644_Final_Slides.pptx" -Spec "$PWD\source\spec.json" -Pdf "$PWD\ElSayyad_CMPUT644_Final_Slides.pdf"
```

Every number comes from `Final Report/generated/keys.txt` (state of 16 November 2026). If a result changes,
change it in `build_final.py` and in `notes.json`.
