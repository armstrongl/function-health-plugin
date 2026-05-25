# Function Health Analysis and Research Plugin for Claude Code

A Claude Code plugin for analyzing Function Health biomarker data and researching health evidence using functional and longevity medicine principles.

Tells you which of your biomarkers are outside optimal ranges — not just standard lab ranges — spots patterns across body systems that single-marker analysis misses, and gives you prioritized, evidence-backed recommendations for what to do about it. Also includes a research skill for investigating health evidence from PubMed, Cochrane, and clinical databases.

*Last updated: 2026-05-25*

## Table of contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Setup](#setup)
- [Usage](#usage)
- [Example output](#example-output)
- [Skills](#skills)
- [Reference library](#reference-library)
- [Limitations](#limitations)
- [Marketplace](#marketplace)

## Prerequisites

- Claude Code CLI, Claude Desktop, or Claude.ai account
- Function Health account with test results (for biomarker analysis)
- Function Health MCP server configured (for biomarker analysis; see [Setup](#setup) below)
- [uv](https://docs.astral.sh/uv/) (only needed for updating reference data — not required for normal usage)

The research skill works independently and does not require a Function Health account or MCP server.

## Installation

From a marketplace:

```bash
claude plugin install function-health@<marketplace-name>
```

Replace `<marketplace-name>` with the marketplace where the plugin is published. You can also use the interactive `/plugin install` command from within a Claude Code session.

For local development (session-scoped only):

```bash
claude --plugin-dir /path/to/function-health-plugin
```

## Setup

### Function Health MCP server

This plugin requires the Function Health MCP server to be connected separately — the plugin does not bundle or manage the MCP server itself.

**Option A: Managed integration (no setup needed)**

If you use Claude.ai or Claude Desktop, Function Health may be available as a managed integration — a pre-configured MCP server that Anthropic hosts for you. To check:

1. Open Claude.ai and go to your integration settings, or check Claude Desktop's MCP server list
2. Look for "Function Health" in the available or connected integrations
3. If it's listed, enable it — the MCP tools will be available automatically with no further setup

**Option B: Manual setup**

If Function Health is not available as a managed integration, you need to add the MCP server manually. This requires knowing the command to start the Function Health MCP server (the server package, its install location, or a Docker command — depending on how the server is distributed).

```bash
claude mcp add function-health -- <command-to-start-server>
```

Replace `<command-to-start-server>` with the actual command for your Function Health MCP server installation. Consult the Function Health MCP server's own documentation for installation instructions and the correct start command.

**Required MCP tools**

Whichever path you use, the plugin expects three MCP tools from the server:

- `overall_summary` — total in-range/out-of-range counts and directional trends
- `category_summary` — detailed breakdown by health category
- `get_action_plans` — Function Health's protocol recommendations

### Personalization (recommended)

Create a `PERSONALIZATION.md` file in your project directory to tailor the analysis to your context. This tells the analysis skill your age, sex, health goals, exercise habits, dietary approach, supplements, conditions, and medications so it can adjust interpretations. Without it, the skill will ask for this context before analyzing.

**If you cloned or have the plugin source:**

```bash
cp PERSONALIZATION.md.example PERSONALIZATION.md
```

**If you installed via `claude plugin install`:**

The plugin files are managed by Claude Code and not in your working directory. Create `PERSONALIZATION.md` in your project directory using this template:

```markdown
# Personalization

## Demographics
- **Age:**
- **Sex:**

## Health goals
-

## Exercise
- **Type:**
- **Frequency:**
- **Duration:**

## Dietary approach

## Current supplements
-

## Known conditions
-

## Current medications
-

## Additional context
```

Fill in whatever details are relevant — the more context you provide, the more tailored the analysis.

### Verify your setup

After installation and setup, confirm everything is working:

1. **Check the plugin is loaded:**

   ```bash
   claude plugin list
   ```

   You should see `function-health` in the output.

2. **Check MCP tools are connected:**

   ```bash
   claude mcp list
   ```

   You should see `function-health` with three tools (`overall_summary`, `category_summary`, `get_action_plans`). If the tools are missing, revisit the [MCP server setup](#function-health-mcp-server) above.

3. **Try a test prompt:**
   Ask Claude "What Function Health tools do you have access to?" — it should list the three tools above.

## Usage

The plugin provides two skills that trigger automatically based on your request.

**Biomarker analysis** — triggers when you ask about your health data:

- "Analyze my Function Health results"
- "What do my biomarkers mean?"
- "Review my blood work"
- "How are my labs looking?"
- "My fasting insulin is 14, is that normal?"

The analysis skill follows a structured protocol: pulls data from Function Health MCP tools, applies optimal ranges, checks for cross-system patterns, cross-references with Function Health's own action plans, and produces a prioritized analysis.

**Health research** — triggers when you ask to investigate evidence:

- "Research this biomarker"
- "What does the evidence say about berberine for insulin resistance?"
- "Is there new research on optimal vitamin D levels?"
- "Update the ranges for fasting insulin"
- "What are the risks of long-term PPI use?"

The research skill searches PubMed, Cochrane, and Google Scholar, evaluates source quality using a tiered trust model, and produces evidence-graded findings.

## Example output

Here is a truncated example of what the analysis skill produces. Actual output varies based on your biomarker data and personalization context.

> ### Executive summary
>
> 1. **Fasting insulin of 14 uIU/mL suggests early insulin resistance** despite normal fasting glucose (88 mg/dL). Insulin typically rises 5-10 years before glucose becomes abnormal — this is the window where lifestyle intervention is most effective.
> 2. **Vitamin D at 28 ng/mL is below the optimal range of 40-60 ng/mL.** While above the clinical "sufficient" threshold of 20-30, levels below 40 are associated with reduced immune modulation and increased autoimmune risk.
> 3. **Cross-system pattern detected: early metabolic-inflammatory cascade.** Elevated fasting insulin + hs-CRP of 2.1 mg/L + triglycerides of 118 mg/dL form a cluster that suggests systemic metabolic inflammation, even though each marker is within standard lab range.
>
> ### Recommendations
>
> **Lifestyle:** Zone 2 cardio 3x/week (150+ min total) has the strongest evidence for improving insulin sensitivity independent of weight loss.
>
> **Supplementation:** Vitamin D3 5000 IU daily with fat-containing meal. Retest in 8-12 weeks to confirm response. Target: 40-60 ng/mL.
>
> **Discuss with your doctor:** Fasting insulin trend — if this is a new elevation, consider a follow-up HOMA-IR calculation or oral glucose tolerance test to quantify insulin resistance.

## Skills

### function-health-analysis

Core biomarker analysis skill. Applies a three-layer interpretation framework:

1. **Optimal range comparison** — uses evidence-backed functional ranges that are tighter than standard lab ranges (e.g., fasting insulin 2-5 vs. lab normal of up to 24.9)
2. **Trend analysis** — evaluates whether changes between tests exceed biological variation using Reference Change Values
3. **Cross-system pattern recognition** — detects multi-marker patterns across categories (metabolic-inflammatory cascade, early insulin resistance, subclinical thyroid dysfunction, nutrient absorption failure, hepato-metabolic stress, cardiovascular risk clustering)

Includes curated reference files for optimal ranges, biological pathways, cross-system patterns, intervention mapping, and supplement forms/dosages/interactions.

### conducting-health-research

Evidence synthesis skill for searching, evaluating, and synthesizing health literature. Operates in six modes:

1. **Biomarker research** — recent evidence on clinical significance, optimal ranges, and disease associations
2. **Intervention/supplement evidence** — RCTs, meta-analyses, and systematic reviews with dosage, effect sizes, and safety data
3. **Mechanism investigation** — biological pathways behind biomarker findings
4. **Range validation** — checks whether current optimal targets still reflect the latest evidence
5. **Clinical question** — general evidence synthesis for clinical topics
6. **Reference update** — systematic review of existing reference content against current evidence

Uses a six-step workflow (frame → search → evaluate → extract → synthesize → output) with a tiered trust model for source quality and evidence grading for confidence levels. Integrates with the analysis skill to validate and update its reference content.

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

## Limitations

This plugin is not medical advice. It does not diagnose conditions or prescribe medications. Always consult a qualified healthcare provider before making health decisions based on biomarker analysis.

- **Optimal ranges represent one interpretation framework.** The functional and longevity medicine ranges used here are tighter than standard lab ranges and are informed by sources including Peter Attia's longevity-focused thresholds, Optimal DX functional ranges, and Fullscript clinical guidance. These ranges are evidence-backed but are not universally agreed upon in the medical community.
- **The tool supplements but does not replace clinical judgment.** A healthcare provider has access to your full medical history, physical exam, and clinical context that no biomarker analysis tool can replicate.
- **Research skill findings are evidence-graded but reflect available literature at time of search.** The research skill never presents preliminary findings as established fact, but medical evidence evolves. Findings should be verified against current literature when making decisions.

## Marketplace

This plugin includes a `marketplace.json` for standalone distribution. See the marketplace file for installation details.
