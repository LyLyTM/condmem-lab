"""Exact-arithmetic audit of the conditional-memory deletion abstract.

Source: arXiv:2612.46491 (Komianos, Prakash, submitted 29 Dec 2026).
Only the official abstract was read; no model is reproduced. Every
headline number below is verbatim from that abstract and combined with
fractions.Fraction so each implication is exact. Toy models are labelled.
"""
import math
from fractions import Fraction as F

# --- Headline numbers, verbatim from the abstract ---
REVERSE_SWAP_ZERO_RUNS = 10          # reverse swap transfers zero success, 10/10 runs
NATIVE_ELIGIBLE_RUNS = 4             # swap result holds in 4 eligible native runs
NATIVE_BYPASS_PPL_RISE = F(2149, 100)   # +21.49% clean perplexity when bypassed
WHOLE_TABLE_BEFORE = F(951, 10)      # attack success 95.1% in one run
WHOLE_TABLE_AFTER = F(0)             # whole-table restoration -> zero
FINAL_ROW_AFTER = F(948, 10)         # final-row zeroing leaves 94.8%
CLEAN_PPL_RISE_410M = F(80, 10)      # +8.0% at highest BF16 table rate
CLEAN_PPL_RISE_14B = F(71, 10)       # +7.1% at highest BF16 table rate
REMOVAL_PP = (F(983, 10), F(100))    # target removal 98.3-100 points, row-confined
DURABILITY_STEPS = 512               # deleted mapping absent through 512 steps
SHARED_ROWS = 8                      # two mappings share eight rows
SHARED_RUNS = 4                      # full-address zeroing erases both, 4/4
EXCLUSIVE_MAX_HITS = 1               # older response at most 1 hit ...
EXCLUSIVE_PROMPTS = 1024             # ... in 1,024 prompts; newer kept 4/4
MODEL_SIZES_M = (388, 410, 500, 1400, 1500)  # native 388M + retrofitted four


def zero_event_upper_bound(n, alpha=0.05):
    """One-sided Clopper-Pearson upper bound after 0 successes in n runs."""
    return 1.0 - alpha ** (1.0 / n)


def all_event_lower_bound(n, alpha=0.05):
    """One-sided Clopper-Pearson lower bound after n successes in n runs."""
    return alpha ** (1.0 / n)


def final_row_removed_pp():
    return WHOLE_TABLE_BEFORE - FINAL_ROW_AFTER


def final_row_removed_share():
    """Share of the mapping the final addressed rows account for (linear toy)."""
    return final_row_removed_pp() / WHOLE_TABLE_BEFORE


def whole_vs_final_pp_ratio():
    return (WHOLE_TABLE_BEFORE - WHOLE_TABLE_AFTER) / final_row_removed_pp()


def residual_after_removal_pp(removal_pp, baseline_pp=F(100)):
    return baseline_pp - removal_pp


def exclusive_hit_rate():
    return F(EXCLUSIVE_MAX_HITS, EXCLUSIVE_PROMPTS)


def wilson_interval(k, n, z=1.959964):
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def ppl_rise_to_nats(rise_pct):
    """Perplexity rise -> added nats/token: ln(1 + rise/100)."""
    return math.log1p(float(rise_pct) / 100.0)


def durability_rule_of_three():
    """Toy per-step re-emergence ceiling if 512 steps were independent trials."""
    return F(3, DURABILITY_STEPS)


def shared_fraction(exclusive_rows):
    """Share of one address that is shared, given e exclusive rows (toy)."""
    return F(SHARED_ROWS, SHARED_ROWS + exclusive_rows)


def model_size_span():
    return F(max(MODEL_SIZES_M), min(MODEL_SIZES_M))


# --- Toy leakage model ---
# Suppose a mapping's signal splits: share s inside its addressed rows,
# share 1-s leaked elsewhere (backbone / other rows). Erasing addressed
# rows can remove at most share s under a linear-signal toy. The abstract's
# two regimes pin s near opposite ends.
def implied_addressed_share(before_pp, after_pp):
    return (before_pp - after_pp) / before_pp
