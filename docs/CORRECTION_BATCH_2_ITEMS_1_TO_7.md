# Correction Batch 2 — Title, Abstract, Capabilities B–E, and Co-occurrence

**Source of truth:** reconciled manuscript `paper/Hetero.tex` and the evidence tables embedded in it. The separate 293-record workbook was not used because it conflicts with the reconciled 291-study PDF flow.

## Outcome

The seven requested corrections have been addressed in manuscript order. The title and PRISMA counts were retained. The abstract is exactly 170 words. Capabilities B–E were rescored from the manuscript evidence tables, and the abstract, results, tables, figures, limitations, and conclusion were made consistent with the corrected classifications.

| Capability | Demonstrated | Partially demonstrated | Not demonstrated/reported | Total |
|---|---:|---:|---:|---:|
| A — Live-resource-driven compression | 0 | 1 | 290 | 291 |
| B — Convergence under model mismatch | 1 | 57 | 233 | 291 |
| C — Contribution-integrity verification | 34 | 12 | 245 | 291 |
| D — Operation-specific verification cost | 3 | 79 | 209 | 291 |
| E — Heterogeneous multi-tier physical evaluation | 6 | 46 | 239 | 291 |

Corrected co-occurrence: 41 studies have at least one Demonstrated classification; 38 have exactly one and three have exactly two. The three two-capability studies combine C and D. No study has three or more Demonstrated classifications, and none demonstrates all five because Capability A has zero Demonstrated cases.

## Corrections in requested order

1. **Title — no change.** Confirmed at `paper/Hetero.tex`, line 17. It remains consistent with the master instruction.

2. **Abstract PRISMA arithmetic — retained.** At line 26, the flow remains 4,475 identified, 3,117 unique records screened, 323 full texts assessed, and 291 studies included. These values remain internally consistent with the PRISMA section.

3. **Abstract capability counts — corrected.** The disputed old values 0, 5, 39, 8, and 22 were removed from the abstract. Rescoring produced A=0, B=1, C=34, D=3, and E=6 Demonstrated cases. Exact results appear at lines 834, 982, 1794, and 2051; the corrected summary is at line 2975.

4. **Co-occurrence — recalculated.** The old “17 studies” statement was removed because it mixed non-equivalent partial classifications. Corrected Demonstrated-only co-occurrence appears at line 2507: 41 studies have at least one Demonstrated capability, 38 have one, three have two, none has three or more, and none has all five.

5. **Vocabulary — standardized.** Active narrative and assessment rules now use **Demonstrated**, **Partially demonstrated**, and **Not demonstrated/reported**. Figure 4 uses D/P/N–NR and defines the codes. The revised figure is referenced at line 426.

6. **Capability C — renamed and rescored.** The construct is now **contribution-integrity verification** throughout the active manuscript. Five of the previous 39 candidates were downgraded to Partially demonstrated because they authenticated, recorded, incentivized, or scored claims without establishing claim truth. The corrected result is 34/12/245 at lines 982–993.

7. **Capability D — narrowed and rescored.** The construct is now **operation-specific verification cost**. The manuscript distinguishes proof checking, proof generation, storage, contract-call count, gas, and total-round cost. Five of eight former Demonstrated candidates were downgraded, leaving 3/79/209. The corrected result and explanations are at lines 1794 and 1828; the table classifications are at lines 1951–2034.

## Figure and table consistency audit for this batch

- **Figure 4:** corrected C and D labels and replaced Yes/Partial/No with D/P/N–NR plus a full legend.
- **Former Figure 7 capability-coverage chart:** removed because it encoded superseded B–E totals. This also reduces page pressure.
- **Former Figure 12 overlap chart:** removed because it encoded superseded co-occurrence counts. This also reduces page pressure.
- **Capability B evidence table:** recoded to D/P. Only GP-MGFL explicitly connects its theorem to the implemented model mismatch.
- **Capability C table:** retained as a 39-candidate evidence audit; the text identifies the five Partially demonstrated cases and the 34 Demonstrated cases.
- **Capability D table:** corrected from three “Yes” plus five “Disputed” followed by the contradictory claim that all eight were finally Yes. It now records three D and five P classifications.
- **Capability E table:** retained as a 22-candidate evidence audit; the text identifies six D, eight P, and eight N–NR cases.

## Verification status

- Abstract word count: **170**.
- Every capability row sums to **291**.
- Corrected Demonstrated counts sum to 44 capability assignments; with three C–D overlaps, this yields 41 unique studies with at least one Demonstrated classification.
- Local LaTeX compilation could not be run because no TeX engine is installed in this workspace. HiTeX must compile the pushed source to confirm the final page count and any visual overflow. Removing two obsolete figures should reduce the current 27-page build toward the 25-page target.
