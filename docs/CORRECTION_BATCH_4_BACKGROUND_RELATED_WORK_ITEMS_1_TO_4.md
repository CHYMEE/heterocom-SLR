# Correction Batch 4 — Section II: Background and Related Work

**Source of truth:** reconciled `paper/Hetero.tex`, the active contribution-integrity evidence table, and the study-level roles recorded in the manuscript.

## Outcome

All four requested items were addressed. The six contribution-integrity targets are now identical in the Background, Figure 8, and the contribution-integrity evidence table. The audit also found and corrected a numerical inconsistency in Figure 8: its previous bars did not equal the target codes in the table.

## Corrections in requested order

1. **Capability definitions, Figure 8, and Table VII — aligned.**

   The six targets remain distinct:

   - Identity
   - Provenance
   - Artifact integrity
   - Execution correctness
   - Contribution quality
   - Resource/compression claims

   The definitions appear at `paper/Hetero.tex`, lines 165–177. The former extra phrase “policy compliance” was removed because it introduced a seventh target. Figure 8 now uses “Resource/compression claims,” not “Resource/compression metadata.” Table codes map stored-chunk integrity to artifact integrity and use `RS` for resource/compression claims.

   A recount of the active table rows produced the corrected Figure 8 values:

   | Target | Table-derived assignments |
   |---|---:|
   | Identity | 6 |
   | Provenance | 5 |
   | Artifact integrity | 23 |
   | Execution correctness | 20 |
   | Contribution quality | 12 |
   | Resource/compression claims | 1 |

   Figure 8 and its caption are at lines 982–989. The caption now explains that the bars count target assignments across 39 candidate studies, not unique studies or Demonstrated classifications. The table code definitions are at lines 1354–1359 and 1764–1766.

2. **Missing period after Figure 3 — verified.** The Related Work sentence at line 195 is complete and ends with a period. It now states the review’s unit of analysis clearly.

3. **Table I dependency and uncovered-combination claim — corrected.** The paragraph at line 198 no longer claims that no previous review covers the combination. It defines the present review’s evidence dimensions and explicitly states that this is not an exhaustive claim about all prior reviews. This is appropriate because Table I remains a representative descriptive comparison rather than a full systematic comparison with search periods, included-study counts, and quality-assessment columns.

4. **Reference-role accuracy — enforced.** A boundary statement at line 181 now specifies that primary-study citations identify only the exact object, operation, device role, or mismatch recorded in the reconciled extraction. A citation is not treated as evidence of a Demonstrated capability unless its study-level row satisfies the corresponding operational rule. The opening IIoT paragraph was also narrowed to describe cited blockchain roles without implying a capability classification.

## Image audit result

The original Figure 8 displayed 10, 5, 19, 17, 11, and 1. Those values did not match the active table codes. The corrected version, `paper/figures/Figure_8_Contribution_Integrity_Targets_v4_No_Icons.png`, displays 6, 5, 23, 20, 12, and 1 and uses the same six target definitions as the text and table. All decorative icons on the left were removed at the author's request; the labels are now aligned in a clean text column.

The image-editing skill was used only to update the Figure 8 labels, values, bar lengths, and axis; the category order and visual structure were preserved.

## Verification

- Abstract: **170 words**.
- Active duplicate labels: **0**.
- Missing cross-references: **0**.
- Missing citation keys: **0**.
- Missing graphics: **0**.
- Figure 8 values agree with the active table-code recount.
- Local PDF compilation remains unavailable because no TeX engine is installed; HiTeX should be used for final layout and page-count confirmation.
