# Skills

## function-health-analysis

Core biomarker analysis skill. Applies a three-layer interpretation framework:

1. **Optimal range comparison** — uses evidence-backed functional ranges that are tighter than standard lab ranges (e.g., fasting insulin 2-5 vs. lab normal of up to 24.9)
2. **Trend analysis** — evaluates whether changes between tests exceed biological variation using Reference Change Values
3. **Cross-system pattern recognition** — detects multi-marker patterns across categories (metabolic-inflammatory cascade, early insulin resistance, subclinical thyroid dysfunction, nutrient absorption failure, hepato-metabolic stress, cardiovascular risk clustering)

Includes curated reference files for optimal ranges, biological pathways, cross-system patterns, intervention mapping, and supplement forms/dosages/interactions.

## conducting-health-research

Evidence synthesis skill for searching, evaluating, and synthesizing health literature. Operates in six modes:

1. **Biomarker research** — recent evidence on clinical significance, optimal ranges, and disease associations
2. **Intervention/supplement evidence** — RCTs, meta-analyses, and systematic reviews with dosage, effect sizes, and safety data
3. **Mechanism investigation** — biological pathways behind biomarker findings
4. **Range validation** — checks whether current optimal targets still reflect the latest evidence
5. **Clinical question** — general evidence synthesis for clinical topics
6. **Reference update** — systematic review of existing reference content against current evidence

Uses a six-step workflow (frame, search, evaluate, extract, synthesize, output) with a tiered trust model for source quality and evidence grading for confidence levels. Integrates with the analysis skill to validate and update its reference content.

## Reference library

### Analysis skill references

7 curated references and 5 fetched references from authoritative sources:

- `optimal-ranges.md` — 20+ biomarkers with evidence-backed optimal vs. lab-normal ranges
- `cross-system-patterns.md` — 6 multi-marker patterns with mechanisms
- `biological-pathways.md` — mechanistic pathways connecting biomarkers to physiology
- `intervention-mapping.md` — tiered recommendations by evidence strength
- `vitamins-minerals-compounds.md` — supplement forms, dosages, interactions, contraindications
- `reputable-sources.md` — source evaluation framework
- `fetch-references.md` — workflow for updating references from web sources

To update fetched references when web access is available:

```bash
uv run skills/function-health-analysis/scripts/fetch_ranges.py
```

### Research skill references

4 curated references for evidence methodology:

- `source-evaluation.md` — evaluation framework, trust tiers, red flags, and skepticism protocol
- `evidence-grading.md` — confidence grading criteria and marker-vs-outcome distinction
- `pubmed-search-guide.md` — MeSH terms, query construction, and search strategy templates
- `health-source-directory.md` — domain-specific sources beyond PubMed and Google Scholar

To update health source directory resources when web access is available:

```bash
uv run skills/conducting-health-research/scripts/fetch_resources.py
```
