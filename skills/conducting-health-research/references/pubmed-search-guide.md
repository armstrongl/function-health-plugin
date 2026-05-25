# PubMed search guide

Practical reference for constructing effective PubMed and Google Scholar searches via web search tools. Since this skill uses web search rather than the PubMed E-utilities API, query construction must account for how web search engines interpret biomedical terms.

## PubMed web search strategies

### Direct PubMed URL construction

The most reliable way to search PubMed via web fetch is to construct a PubMed search URL directly. PubMed's search interface accepts URL-encoded queries.

**Base URL:** `https://pubmed.ncbi.nlm.nih.gov/?term=`

**Query construction:**

- Boolean operators must be capitalized: AND, OR, NOT.
- MeSH terms use bracket notation: `"Vitamin D"[MeSH]`
- Field tags restrict search scope: `[Title]`, `[Title/Abstract]`, `[MeSH]`, `[Author]`
- Publication type filters: `"systematic review"[Publication Type]`, `"meta-analysis"[Publication Type]`, `"randomized controlled trial"[Publication Type]`
- Date range: `"2020/01/01"[Date - Publication] : "2025/12/31"[Date - Publication]`
- Human studies only: `"humans"[MeSH Terms]`
- Sort by relevance (default) or date: append `&sort=date`

**Example queries:**

Systematic reviews on berberine and insulin resistance (last 5 years):
```
berberine[Title/Abstract] AND (insulin resistance[MeSH] OR "fasting glucose"[Title/Abstract]) AND ("systematic review"[Publication Type] OR "meta-analysis"[Publication Type]) AND "2020"[Date - Publication] : "2026"[Date - Publication]
```

Vitamin D optimal levels and mortality:
```
"vitamin D"[MeSH] AND (mortality[MeSH] OR "all-cause mortality"[Title/Abstract]) AND ("cohort studies"[MeSH] OR "prospective studies"[MeSH]) AND "25-hydroxyvitamin D"[Title/Abstract]
```

GGT and cardiovascular risk within normal range:
```
"gamma-glutamyltransferase"[MeSH] AND ("cardiovascular diseases"[MeSH] OR "cardiovascular mortality"[Title/Abstract]) AND "normal range"[Title/Abstract]
```

### Web search query patterns

When using general web search tools to find PubMed articles, use these patterns for precision.

**Pattern 1: Site-restricted search.**
```
site:pubmed.ncbi.nlm.nih.gov [topic] [study type] [timeframe]
```
Example: `site:pubmed.ncbi.nlm.nih.gov berberine insulin resistance meta-analysis 2023 2024 2025`

**Pattern 2: Scholar-to-PubMed bridge.**
Search Google Scholar first to find relevant papers, then look up the PMIDs on PubMed for structured metadata.

**Pattern 3: Cochrane-specific search.**
```
site:cochranelibrary.com [topic] systematic review
```
Example: `site:cochranelibrary.com homocysteine B vitamins cardiovascular events`

## MeSH term reference

MeSH (Medical Subject Headings) are the controlled vocabulary used to index PubMed articles. Using MeSH terms produces more precise results than free-text searches because they capture synonyms and related concepts.

### Biomarker MeSH terms

| Biomarker | MeSH term | Related terms |
|-----------|-----------|---------------|
| Fasting glucose | Blood Glucose | Fasting Blood Glucose, Glycemia |
| Fasting insulin | Insulin | Fasting Insulin, Hyperinsulinemia |
| HbA1c | Glycated Hemoglobin A | Hemoglobin A, Glycosylated; HbA1c |
| Total cholesterol | Cholesterol | Hypercholesterolemia |
| LDL-C | Cholesterol, LDL | LDL Cholesterol, Low-Density Lipoproteins |
| HDL-C | Cholesterol, HDL | HDL Cholesterol, High-Density Lipoproteins |
| Triglycerides | Triglycerides | Hypertriglyceridemia |
| ApoB | Apolipoproteins B | Apolipoprotein B-100, Apolipoprotein B-48 |
| Lp(a) | Lipoprotein(a) | Lp(a), Apolipoprotein(a) |
| hs-CRP | C-Reactive Protein | High-Sensitivity CRP, hsCRP |
| Homocysteine | Homocysteine | Hyperhomocysteinemia |
| ALT | Alanine Transaminase | SGPT, ALT, Alanine Aminotransferase |
| GGT | gamma-Glutamyltransferase | GGT, Gamma-glutamyl transpeptidase |
| TSH | Thyrotropin | Thyroid-Stimulating Hormone, TSH |
| Free T3 | Triiodothyronine | Free Triiodothyronine, FT3 |
| Free T4 | Thyroxine | Free Thyroxine, FT4 |
| Vitamin D | Vitamin D | 25-Hydroxyvitamin D, Calcifediol, Cholecalciferol |
| Ferritin | Ferritins | Serum Ferritin |
| Vitamin B12 | Vitamin B 12 | Cobalamin, Cyanocobalamin |
| Folate | Folic Acid | Folate, 5-Methyltetrahydrofolate |
| Magnesium | Magnesium | Hypomagnesemia, Serum Magnesium |
| DHEA-S | Dehydroepiandrosterone Sulfate | DHEAS, DHEA Sulfate |
| Testosterone | Testosterone | Free Testosterone, Bioavailable Testosterone |
| Omega-3 Index | Fatty Acids, Omega-3 | EPA, DHA, Eicosapentaenoic Acid, Docosahexaenoic Acid |
| Cortisol | Hydrocortisone | Cortisol, Salivary Cortisol |

### Condition and outcome MeSH terms

| Concept | MeSH term | Use for |
|---------|-----------|---------|
| Insulin resistance | Insulin Resistance | Metabolic research, HOMA-IR studies |
| Metabolic syndrome | Metabolic Syndrome | Multi-marker metabolic research |
| NAFLD | Non-alcoholic Fatty Liver Disease | Liver-metabolic pattern research |
| Atherosclerosis | Atherosclerosis | Cardiovascular risk research |
| Cardiovascular disease | Cardiovascular Diseases | Outcome studies, risk factor research |
| All-cause mortality | Mortality | Survival analysis, risk threshold studies |
| Thyroid disorders | Thyroid Diseases | Subclinical hypothyroidism, Hashimoto's |
| Osteoporosis | Osteoporosis | Bone marker research |
| Inflammation | Inflammation | Inflammatory biomarker research |

### Study type filters

| Study type | MeSH/Publication Type | When to use |
|------------|----------------------|-------------|
| Systematic review | Systematic Review[Publication Type] | Finding existing evidence syntheses |
| Meta-analysis | Meta-Analysis[Publication Type] | Finding pooled effect estimates |
| RCT | Randomized Controlled Trial[Publication Type] | Intervention effectiveness |
| Cohort study | Cohort Studies[MeSH] | Risk associations, biomarker thresholds |
| Prospective study | Prospective Studies[MeSH] | Longitudinal biomarker-outcome associations |
| Clinical guideline | Practice Guideline[Publication Type] | Current clinical recommendations |

## Search strategy templates

Use these templates as starting points. Modify based on the specific research question.

### Template 1: Optimal range for a biomarker

Goal: find prospective studies that define risk thresholds for a biomarker.

```
"[biomarker MeSH]"[MeSH] AND ([outcome MeSH, e.g., "Mortality" OR "Cardiovascular Diseases"]) AND ("risk" OR "threshold" OR "optimal" OR "target") AND ("cohort studies"[MeSH] OR "prospective studies"[MeSH] OR "meta-analysis"[Publication Type])
```

Also search: `[biomarker] optimal range site:examine.com` and `[biomarker] functional range site:optimaldx.com`

### Template 2: Supplement or intervention effectiveness

Goal: find RCTs and meta-analyses on an intervention's effect on specific biomarkers or outcomes.

```
"[intervention]"[Title/Abstract] AND ("[target biomarker MeSH]"[MeSH] OR "[target outcome MeSH]"[MeSH]) AND ("randomized controlled trial"[Publication Type] OR "meta-analysis"[Publication Type]) AND "humans"[MeSH Terms]
```

Also search: `[intervention] [biomarker] site:examine.com` for the evidence summary.

### Template 3: Mechanism or pathway research

Goal: understand why a biomarker is elevated or the biological pathway connecting markers.

```
"[biomarker MeSH]"[MeSH] AND ("pathophysiology" OR "mechanism" OR "etiology" OR "pathogenesis") AND ("review"[Publication Type])
```

For cross-marker connections: `"[marker A MeSH]"[MeSH] AND "[marker B MeSH]"[MeSH] AND ("association" OR "correlation" OR "pathway")`

### Template 4: Drug-nutrient or supplement interaction

Goal: find evidence on interactions between a medication and a nutrient or supplement.

```
"[drug name]"[MeSH] AND "[nutrient/supplement]"[MeSH] AND ("drug interactions"[MeSH] OR "herb-drug interactions"[MeSH] OR "food-drug interactions"[MeSH])
```

Also search: `[drug] [supplement] interaction site:examine.com` and check the Natural Medicines Database if accessible.

### Template 5: Safety and adverse effects

Goal: assess long-term safety of a supplement or intervention.

```
"[intervention]"[Title/Abstract] AND ("adverse effects"[Subheading] OR "toxicity"[Subheading] OR "safety" OR "side effects") AND ("humans"[MeSH Terms])
```

## Google Scholar search tips

Google Scholar is better than PubMed for finding very recent papers (pre-indexing), preprints, and for assessing citation counts.

- **Date restriction.** Use the "Since [year]" filter or add the year range to the query: `berberine insulin resistance 2023..2026`
- **Exact phrases.** Use quotes: `"omega-3 index" cardiovascular`
- **Exclude patents and citations.** Append `-patent -citation` if results are cluttered.
- **Author search.** `author:"Attia P"` or `author:"Masterjohn C"`
- **Citation count as quality proxy.** A paper with 500+ citations has been widely engaged with. A paper with 0 citations published 2+ years ago may have been ignored for a reason. Citation count is a rough heuristic, not a quality measure.

## Interpreting search results

- **Prioritize recency for evolving topics.** If a 2024 meta-analysis contradicts a 2018 meta-analysis, the newer one likely includes more recent trials. Check whether it explicitly updates or supersedes the older one.
- **Check the abstract for study design and sample size.** Before committing to a full read, the abstract usually contains enough to assess whether the study is worth reading in full.
- **Look for Cochrane reviews first.** If a Cochrane review exists on the topic, it is almost always the best starting point. Search `site:cochranelibrary.com [topic]` before diving into individual studies.
- **Watch for retracted papers.** PubMed marks retractions, but web search results may surface retracted papers without clear labeling. If a finding seems too good to be true or contradicts everything else, check the paper's PubMed entry for retraction notices.
