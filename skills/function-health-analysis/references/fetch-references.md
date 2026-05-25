# Fetching and updating reference content

The curated reference files (optimal-ranges.md, cross-system-patterns.md, intervention-mapping.md) provide reliable baseline data that works without web access. The fetch script pulls latest content from authoritative sources so the agent can verify and update these baselines.

## When to run

Run the fetch script in these situations:

- Before a major analysis when the user wants the latest evidence.
- When a reference value feels outdated or a user questions a specific range.
- Periodically as part of skill maintenance (quarterly is reasonable for biomarker ranges).
- After installing or updating the skill.

## How to run

From the skill's root directory:

```bash
uv run scripts/fetch_ranges.py
```

The script fetches content from Fullscript, Optimal DX, EFLM biological variation database, and Lamkin Clinic. It saves fetched content to `references/fetched/` without overwriting the curated reference files.

## How to use fetched content

After running the fetch script, compare the fetched content against the curated reference files:

1. Read the fetched files in `references/fetched/`.
2. Compare against `references/optimal-ranges.md`, `references/cross-system-patterns.md`, and `references/intervention-mapping.md`.
3. If new evidence or updated ranges are found, update the curated files.
4. If the fetched content is less useful than the curated content (common with HTML-heavy pages), keep the curated version.

The curated files are the authoritative baseline. Fetched content is supplementary evidence for verification.

## Authoritative sources

| Source | URL | What it provides |
| --- | --- | --- |
| Fullscript | https://fullscript.com/lab-interpretation-in-functional-medicine | Optimal biomarker ranges with clinical context. |
| Optimal DX | https://www.optimaldx.com/optimal-range | Functional blood chemistry ranges for 123 biomarkers. |
| EFLM | https://biologicalvariation.eu/ | Biological variation database with CVI values for RCV calculation. |
| Lamkin Clinic | https://lamkinclinic.com/ggt/ and /alt/ | GGT and ALT clinical references with mortality evidence. |

## Future: conducting-health-research skill

A companion skill named `conducting-health-research` is planned for deeper research workflows. It will handle searching PubMed, evaluating study quality, synthesizing evidence across sources, and updating reference content systematically. Until that skill exists, use web search to verify specific claims when needed.
