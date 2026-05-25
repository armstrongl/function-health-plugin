# Function Health Plugin

Analyze your Function Health biomarkers using functional and longevity medicine ranges — not just standard lab ranges. Spots cross-system patterns that single-marker analysis misses and gives prioritized, evidence-backed recommendations.

## Install

Add the marketplace, then install the plugin:

```
/plugin marketplace add larah/function-health-plugin
/plugin install function-health@function-health
```

Or load locally for development:

```bash
claude --plugin-dir /path/to/function-health-plugin
```

## Prerequisites

- Claude Code CLI, Claude Desktop, or Claude.ai
- Function Health account with test results
- Function Health MCP server connected (see [docs/setup.md](docs/setup.md))

## Skills

| Skill | Triggers on | What it does |
|-------|-------------|--------------|
| **function-health-analysis** | "Analyze my results", "How are my labs?" | Pulls biomarker data, applies optimal ranges, detects cross-system patterns, produces prioritized findings |
| **conducting-health-research** | "Research berberine for insulin resistance", "Update ranges for fasting insulin" | Searches PubMed/Cochrane, evaluates source quality, synthesizes evidence-graded findings |

## Personalization

Create a `PERSONALIZATION.md` in your project directory to tailor analysis to your context (age, goals, supplements, conditions). See [PERSONALIZATION.md.example](PERSONALIZATION.md.example) for the template, or [docs/setup.md](docs/setup.md) for full instructions.

## Limitations

This plugin is not medical advice. Always consult a healthcare provider before making health decisions.

- Optimal ranges represent one interpretation framework (functional/longevity medicine) — tighter than standard lab ranges, evidence-backed but not universally agreed upon
- Supplements clinical judgment, does not replace it
- Research findings reflect available literature at time of search

## Docs

- [Setup guide](docs/setup.md) — MCP server connection, personalization, verification
- [Skills detail](docs/skills.md) — methodology, reference library, update scripts
- [Example output](docs/example-output.md) — sample analysis report

## License

MIT
