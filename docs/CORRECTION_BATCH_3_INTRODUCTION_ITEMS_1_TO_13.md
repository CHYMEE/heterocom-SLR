# Correction Batch 3 — Section I: Introduction

**Manuscript:** Resource-Aware Compression and Blockchain Verification in Heterogeneous Federated Learning for Industrial IoT: A Systematic Literature Review

**Source of truth:** reconciled `paper/Hetero.tex` and its active tables/figures. Archived matrices were not used.

## Outcome

All 13 requested Introduction corrections were checked and addressed. Items already corrected in the preceding batch were verified rather than rewritten unnecessarily. The Introduction, eligibility section, research questions, Related Work discussion, Table V coding, contribution statement, and organization paragraph now use consistent operational language.

## Corrections in requested order

1. **Resource-adaptation spacing — verified.** `paper/Hetero.tex`, line 46 now reads “Resource adaptation. Model compression...” There is no remaining `Resource adaptation.Model` occurrence.

2. **Identical adjacent-domain operational rule — corrected.** The following sentence now appears verbatim in the Introduction at line 40 and in the eligibility criteria at line 395: “An adjacent-domain study was eligible only when it (i) combined FL with blockchain-based verification, (ii) presented a clear compression or verification contribution, and (iii) either addressed a named industrial or critical-infrastructure use case or evaluated a reported device-level resource limit on named constrained hardware.”

3. **Consistent treatment of adjacent domains — clarified.** Lines 40 and 395 explicitly state that the rule applies to finance, healthcare, smart-grid, UAV, vehicular, metaverse, and general-IoT studies. Domain labels alone neither include nor exclude a study. Table V now uses `AD` for “adjacent-domain eligibility rule not met,” rather than the ambiguous “application outside scope” label. Locations: line 40; lines 666–730.

4. **Capability C construct — verified and aligned.** Line 50 defines the broader construct as **contribution-integrity verification** and separates identity, provenance, artifact integrity, execution correctness, contribution quality, and resource/compression truth. This matches the operational rating question later in the Methods.

5. **O(1) terminology — verified and enforced.** Line 52 distinguishes constant storage, constant per-proof time, constant gas per submission, and total cost. The corrected RQ4 and Table VIII use operation-specific scaling variables; the five narrow/unsupported former Demonstrated cases remain Partially demonstrated.

6. **Related Work opening — verified.** Line 191 uses neutral constructions such as “the review in...” and line 193 names Solis et al. No active `Authors. [n]` construction remains.

7. **Unfinished Related Work sentence — completed.** Line 193 now explains the precise difference: the present review applies capability-specific evidence rules to primary studies instead of constructing a general taxonomy.

8. **Unsupported exhaustive novelty claim — removed.** Lines 58 and 196 no longer claim that no prior review covers the combination. Table I is explicitly described as representative and descriptive, not as evidence for exhaustive novelty. The manuscript instead states its own defined scope and unit of analysis.

9. **RQ3 — aligned with the operational score.** Line 67 asks which specified properties—identity, provenance, artifact integrity, execution correctness, contribution quality, or resource/compression truth—are checked against explicit rules, by what mechanisms, and with what evidence.

10. **RQ4 — per-operation versus total cost specified.** Line 68 asks how each operation scales with its stated variable and separately requests proof-generation, ledger-interaction, and total-workflow overhead.

11. **RQ5 — physical hardware only.** Line 69 asks which studies evaluate FL on at least two distinct physical hardware tiers with roles and physical placement established. Simulation, emulation, inference-only evidence, and unclear placement therefore cannot receive a Demonstrated classification.

12. **“Final adjudicated evidence matrix” — removed.** Line 79 now says “an evidence matrix covering 291 included studies.” It does not claim final adjudication while ten missing/placeholder rating pairs and four pending exclusion reasons remain. The five disputed verification classifications were resolved in the previous batch.

13. **Organization paragraph — corrected.** Line 84 now references `Section~\ref{sec:results}`, which renders as Section IV, rather than the former subsection-level `sec:results-main` reference.

## Additional Table V correction

The caption at line 666 is now **“Full-text exclusions and recorded decision codes.”** Eighteen entries use `AD`, meaning the adjacent-domain eligibility rule was not met. Four entries retain `P`, meaning the final exclusion reason still awaits confirmation. This preserves the unresolved status instead of implying final adjudication.

## Verification

- Abstract: **170 words**.
- Active duplicate labels: **0**.
- Missing cross-references: **0**.
- Missing citation keys: **0**.
- Missing graphics: **0**.
- Verbatim adjacent-domain rule occurrences: **2**.
- Local PDF compilation remains unavailable because no TeX engine is installed; HiTeX should be used to confirm page count and layout after pulling.
