"""Bootstrap confidence intervals over reports.

The report is the resampling unit, and all conditions of a report stay together
(proposal, Section 2.5). One set of resamples is drawn per scoring run and shared
by every statistic, so differences between pipelines are paired by construction.

Every statistic is a ratio of sums over reports (a rate, precision, recall, F1) or
a weighted sum of such ratios (net success, a difference between two pipelines).
Per-report numerators and denominators are therefore all the bootstrap needs.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Est:
    value: float           # point estimate (nan when undefined)
    lo: float              # lower bound of the confidence interval
    hi: float              # upper bound
    num: float = float("nan")   # numerator and denominator of a plain ratio, for "12/60" displays
    den: float = float("nan")

    @property
    def defined(self) -> bool:
        return not np.isnan(self.value)

    def fmt(self, pct: bool = True, digits: int | None = None) -> str:
        if not self.defined:
            return "n/a"
        k = 100.0 if pct else 1.0
        d = (1 if pct else 3) if digits is None else digits

        def f(x: float) -> str:
            return f"{round(x * k, d) + 0.0:.{d}f}"          # "+ 0.0" turns -0.0 into 0.0

        if np.isnan(self.lo) or np.isnan(self.hi):
            return f(self.value)
        return f"{f(self.value)} [{f(self.lo)}, {f(self.hi)}]"


NAN = Est(float("nan"), float("nan"), float("nan"))


def _arr(x) -> np.ndarray:
    return np.asarray(x, dtype=float)


class Boot:
    def __init__(self, n_reports: int, resamples: int = 2000, seed: int = 644, confidence: float = 0.95):
        self.n = n_reports
        self.b = resamples
        self.alpha = (1.0 - confidence) / 2.0
        rng = np.random.default_rng(seed)
        self.idx = rng.integers(0, max(n_reports, 1), size=(resamples, max(n_reports, 1))) if n_reports else None

    def _ci(self, samples: np.ndarray) -> tuple[float, float]:
        ok = samples[~np.isnan(samples)]
        if self.n < 2 or ok.size < max(20, self.b // 10):
            return float("nan"), float("nan")
        lo, hi = np.quantile(ok, [self.alpha, 1.0 - self.alpha])
        return float(lo), float(hi)

    def _ratio_samples(self, num: np.ndarray, den: np.ndarray) -> np.ndarray:
        n = num[self.idx].sum(axis=1)
        d = den[self.idx].sum(axis=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(d > 0, n / d, np.nan)

    def ratio(self, num, den) -> Est:
        """sum(num) / sum(den) with a confidence interval."""
        num, den = _arr(num), _arr(den)
        if self.n == 0 or den.sum() <= 0:
            return NAN
        lo, hi = self._ci(self._ratio_samples(num, den))
        return Est(float(num.sum() / den.sum()), lo, hi, float(num.sum()), float(den.sum()))

    def lin(self, terms: list[tuple[float, object, object]]) -> Est:
        """A weighted sum of ratios: sum_k w_k * sum(num_k) / sum(den_k)."""
        if self.n == 0:
            return NAN
        point = 0.0
        samples = np.zeros(self.b)
        for w, num, den in terms:
            num, den = _arr(num), _arr(den)
            if den.sum() <= 0:
                return NAN
            point += w * float(num.sum() / den.sum())
            samples = samples + w * self._ratio_samples(num, den)
        lo, hi = self._ci(samples)
        return Est(point, lo, hi)

    def f1(self, tp, fp, fn) -> Est:
        tp, fp, fn = _arr(tp), _arr(fp), _arr(fn)
        return self.ratio(2 * tp, 2 * tp + fp + fn)

    def macro_f1(self, tp, fp, fn) -> Est:
        """Mean of per-technique F1 over the techniques that occur in gold labels or predictions.

        tp, fp, fn have shape (reports, techniques).
        """
        tp, fp, fn = _arr(tp), _arr(fp), _arr(fn)
        if self.n == 0 or tp.size == 0:
            return NAN

        def macro(t, p, n):
            den = 2 * t + p + n
            ok = den > 0
            f = np.where(ok, 2 * t / np.where(ok, den, 1.0), 0.0)
            cnt = ok.sum(axis=-1)
            return np.where(cnt > 0, f.sum(axis=-1) / np.where(cnt > 0, cnt, 1), np.nan)

        point = float(macro(tp.sum(0), fp.sum(0), fn.sum(0)))
        if np.isnan(point):
            return NAN
        samples = np.full(self.b, np.nan)
        step = 200                       # keep memory modest: (step, reports, techniques)
        for s in range(0, self.b, step):
            ix = self.idx[s:s + step]
            samples[s:s + step] = macro(tp[ix].sum(1), fp[ix].sum(1), fn[ix].sum(1))
        lo, hi = self._ci(samples)
        return Est(point, lo, hi)
