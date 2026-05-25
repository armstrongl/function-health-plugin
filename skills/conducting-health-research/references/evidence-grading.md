# Evidence grading

Framework for assigning confidence levels to research findings. Apply this after synthesizing evidence from multiple sources.

## Confidence levels

Assign one of four confidence levels to every finding or recommendation produced by this skill. The level reflects the overall strength of the evidence base, not just the highest-quality individual source.

### Strong evidence

The finding is supported by convergent evidence from multiple high-quality sources.

**Criteria (all must be met):**

- At least one systematic review or meta-analysis (tier 1) supports the finding, OR at least two well-designed RCTs (tier 2) with consistent results.
- The evidence is consistent across different study populations and settings.
- Effect sizes are clinically meaningful, not just statistically significant.
- No major unresolved contradictions from sources of equal or higher quality.

**Language to use:** "The evidence strongly supports," "multiple RCTs and meta-analyses demonstrate," "there is strong evidence that."

**Examples:**

- Resistance training reduces HbA1c in type 2 diabetes (multiple meta-analyses, consistent effect size of ~0.55% reduction).
- ApoB is a stronger predictor of ASCVD than LDL-C (multiple prospective cohorts, Mendelian randomization studies, professional society consensus).
- Omega-3 supplementation increases the Omega-3 Index (numerous RCTs, dose-response relationship well-established).

### Moderate evidence

The finding is supported by reasonable evidence but has gaps or limitations that prevent a "strong" rating.

**Criteria (at least one):**

- A single well-designed RCT supports the finding, but replication is lacking.
- Multiple large prospective cohort studies show consistent associations, but no RCT has tested the intervention.
- A meta-analysis exists but has significant heterogeneity (I-squared > 50%) or a small number of included studies.
- The evidence is strong for a specific population but may not generalize (e.g., studied in men but applied to women).

**Language to use:** "Moderate evidence suggests," "a well-designed RCT found," "observational data consistently shows, though causation is not established," "the evidence is promising but limited by [specific limitation]."

**Examples:**

- Berberine reduces fasting glucose with effect sizes comparable to metformin in some RCTs, but most trials are small (n<100), short-duration, and conducted in specific populations.
- GGT within the normal range independently predicts cardiovascular mortality (UK Biobank cohort, n=437,000+, but observational design cannot prove causation).
- Vitamin D supplementation above 40 ng/mL is associated with lower all-cause mortality in prospective studies, but RCTs of supplementation to specific targets show mixed results.

### Preliminary evidence

The finding has some supporting evidence but is far from established. It may be hypothesis-generating rather than actionable.

**Criteria (at least one):**

- The evidence comes primarily from animal studies, in vitro research, or mechanistic reasoning (tier 6).
- Only small pilot studies or case series (tier 5) support the finding in humans.
- The finding is based on a single observational study without replication.
- Significant methodological concerns exist in the available studies (no blinding, high dropout, inadequate controls).

**Language to use:** "Preliminary evidence suggests," "animal studies indicate, though human evidence is lacking," "a small pilot study found," "based on mechanistic reasoning, this is plausible but unproven," "this is hypothesis-generating, not actionable without further research."

**Examples:**

- NAC may support glutathione production and reduce oxidative stress markers (mechanistic reasoning is strong, but RCTs on clinical outcomes are limited and inconsistent).
- Certain gut microbiome profiles may influence thyroid function (emerging observational data, no intervention studies).
- Sauna use may improve cardiovascular outcomes (single prospective cohort from Finland, plausible mechanisms, but no RCTs).

### Insufficient evidence

Not enough evidence exists to form a conclusion, or the available evidence is too low-quality to be informative.

**Criteria (at least one):**

- No relevant human studies were found on the specific question.
- The only available sources are tier 5-6 with no convergence.
- Available studies have critical methodological flaws that invalidate their conclusions.
- The evidence base is too heterogeneous to synthesize (conflicting results with no clear pattern).

**Language to use:** "There is insufficient evidence to determine," "no human studies address this question directly," "the available evidence is too limited to support a recommendation," "this remains an open question."

When grading as insufficient, always suggest what type of study would be needed to answer the question (e.g., "a well-designed RCT comparing X to placebo in [population] over [duration] would be needed to answer this").

## The marker-vs-outcome distinction

This is the single most important analytical distinction in health research. It applies every time an intervention is evaluated.

**Marker improvement** means the intervention changes a measurable biomarker value (fasting glucose goes down, vitamin D level goes up, homocysteine decreases).

**Outcome improvement** means the intervention reduces the actual clinical endpoint that matters (fewer heart attacks, lower mortality, fewer fractures, reduced disease incidence).

These are different questions. An intervention can improve a marker without improving outcomes, and sometimes the evidence only exists for the marker.

### When to flag the distinction

Flag it every time a recommendation is based on evidence showing only marker improvement. The user needs to know whether the evidence shows that the intervention makes a number look better, or that it actually reduces disease risk.

### Canonical examples

**Homocysteine and B vitamins.** B vitamins (B6, B12, folate) effectively lower homocysteine levels. Elevated homocysteine is associated with increased cardiovascular risk in observational studies. However, multiple large RCTs (HOPE-2, VITATOPS, NORVIT, SEARCH) and the Cochrane systematic review (Marti-Carvajal et al., 2017) found that B vitamin supplementation to lower homocysteine does NOT reduce cardiovascular events, stroke, or mortality. This is the strongest example of marker improvement without outcome improvement in the functional medicine domain. Do not recommend B vitamins specifically for cardiovascular risk reduction.

**HDL cholesterol and pharmacological raising.** Higher HDL-C is associated with lower cardiovascular risk in observational studies. However, drugs that raise HDL-C (torcetrapib, dalcetrapib, niacin in AIM-HIGH and HPS2-THRIVE) failed to reduce cardiovascular events and in some cases increased harm. HDL-C is now understood as a marker of cardiovascular health rather than a causal protective factor. Do not recommend interventions specifically aimed at raising HDL unless the evidence shows outcome benefit (exercise raises HDL and independently reduces CV risk, but the benefit may not come from the HDL increase itself).

**Antioxidant supplements and oxidative stress markers.** Antioxidant supplements (vitamin E, beta-carotene, vitamin C in high doses) can reduce markers of oxidative stress in blood tests. However, large RCTs (ATBC, CARET, SELECT, Physicians' Health Study II) found no benefit and in some cases increased cancer risk. The marker improvement does not translate to outcome improvement.

### When marker improvement IS relevant

Marker improvement is clinically meaningful when the marker is a validated surrogate endpoint with established causal links to outcomes. Examples where treating the marker is supported:

- **LDL-C / ApoB reduction.** Mendelian randomization, multiple RCTs of statins, ezetimibe, and PCSK9 inhibitors all show that lowering ApoB-containing lipoproteins reduces ASCVD events proportionally to the reduction. The causal link is established.
- **HbA1c reduction in diabetes.** UKPDS and other landmark trials established that HbA1c reduction reduces microvascular complications. The relationship is causal.
- **Blood pressure reduction.** SPRINT and multiple meta-analyses show that lowering blood pressure to specific targets reduces cardiovascular events and mortality.

When citing marker improvement that is supported by validated surrogate endpoint evidence, state this explicitly: "Lowering ApoB is supported as a surrogate endpoint because Mendelian randomization and RCT evidence demonstrates a causal relationship between ApoB-containing lipoproteins and ASCVD events."

## Applying evidence grades in practice

1. **State the grade prominently.** Do not bury the confidence level in a footnote. Lead with it or state it immediately after the finding.
2. **Explain what would change the grade.** For moderate or preliminary findings, note what additional evidence would be needed to upgrade the confidence level.
3. **Do not upgrade based on plausibility.** A finding that "makes sense" mechanistically but lacks clinical evidence remains preliminary regardless of how compelling the mechanism is.
4. **Downgrade for methodological concerns** even when the study design is nominally high-quality. A meta-analysis with high heterogeneity or a small number of included studies is weaker than its tier suggests.
5. **Aggregate across the full evidence base,** not just the best single study. If one meta-analysis supports the finding but three RCTs contradict it, the evidence is conflicted, not strong.
