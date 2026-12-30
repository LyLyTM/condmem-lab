"""Print the audit tables for condmem-lab (abstract arXiv:2612.46491)."""
from fractions import Fraction as F

import condmem_lab as c


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== 1. Zero-transfer swaps: what 0/n actually bounds ==")
for n in (4, 10):
    print(f"0/{n} runs -> one-sided 95% upper bound on transfer rate "
          f"{c.zero_event_upper_bound(n) * 100:.2f}% (rule of three {300 / n:.1f}%)")
print(f"4/4 collateral erasure -> lower bound {c.all_event_lower_bound(4) * 100:.2f}%")

print("\n== 2. Whole table vs final addressed rows (one run) ==")
print(f"attack success {float(c.WHOLE_TABLE_BEFORE)}% -> whole-table restore "
      f"{float(c.WHOLE_TABLE_AFTER)}%, final-row zeroing {float(c.FINAL_ROW_AFTER)}%")
print(f"final rows remove {float(c.final_row_removed_pp())} points = "
      f"{c.final_row_removed_share()} of the mapping ({pct(c.final_row_removed_share())})")
print(f"whole table removes {c.whole_vs_final_pp_ratio()}x more points")

print("\n== 3. Row-confined removal ==")
for r in c.REMOVAL_PP:
    print(f"removal {float(r)} points -> residual "
          f"{float(c.residual_after_removal_pp(r))} points on a 100-point baseline")

print("\n== 4. Shared rows ==")
print(f"exclusive-row restore: older response <= {c.exclusive_hit_rate()} "
      f"({pct(c.exclusive_hit_rate())}), Wilson 95% "
      f"[{c.wilson_interval(1, 1024)[0] * 100:.3f}%, "
      f"{c.wilson_interval(1, 1024)[1] * 100:.3f}%]")
for e in (0, 8, 24, 56):
    print(f"exclusive rows e={e}: shared share of address "
          f"{c.shared_fraction(e)} ({pct(c.shared_fraction(e))})")

print("\n== 5. Perplexity numbers in nats/token ==")
for name, rise in (("native bypass", c.NATIVE_BYPASS_PPL_RISE),
                   ("410M highest rate", c.CLEAN_PPL_RISE_410M),
                   ("1.4B highest rate", c.CLEAN_PPL_RISE_14B)):
    print(f"{name}: +{float(rise)}% perplexity = "
          f"+{c.ppl_rise_to_nats(rise):.4f} nats/token")
print(f"bypass/damage ratios: {c.NATIVE_BYPASS_PPL_RISE / c.CLEAN_PPL_RISE_410M} "
      f"and {c.NATIVE_BYPASS_PPL_RISE / c.CLEAN_PPL_RISE_14B} (different quantities)")

print("\n== 6. Durability and scale ==")
print(f"absent through {c.DURABILITY_STEPS} steps; toy rule-of-three ceiling "
      f"{c.durability_rule_of_three()} per step ({pct(c.durability_rule_of_three())})")
print(f"model sizes {c.MODEL_SIZES_M}M, span {c.model_size_span()} "
      f"(~{float(c.model_size_span()):.2f}x), all <= 1.5B")
