# Product Manager Skills

Product discovery and PRD review grounded in available business rules, with plain-language collaboration and explicit decisions.

[中文说明](README.md)

## Included skills

- **[prd-discovery](skills/prd-discovery/SKILL.md)**: clarify intended outcomes, inspect relevant context, compare product approaches, and document current-to-target rule changes before drafting a PRD.
- **[prd-review](skills/prd-review/SKILL.md)**: review an existing PRD or prototype against available product rules and implementation evidence. Explain issues to product managers; keep technical evidence separate.

The skill instructions are primarily in Chinese. Ask your agent to respond in your preferred language. The workflows can be used separately and do not require a particular repository layout.

## Install

Codex CLI with plugin support:

```bash
codex plugin marketplace add jikefan/product-manager-skills
codex plugin add product-manager@jikefan-pm-skills
```

Claude Code:

```text
/plugin marketplace add jikefan/product-manager-skills
/plugin install product-manager@jikefan-pm-skills
```

Then ask your agent to use `prd-discovery` or `prd-review`. Claude Code also exposes `/product-manager:prd-discovery` and `/product-manager:prd-review`.

For tools that support skill directories, copy `skills/prd-discovery/` and/or `skills/prd-review/` to your tool's skill location, retaining each directory's bundled resources. No plugin installation is required for that route.

This GitHub marketplace is not a claim of listing in an official public plugin directory. Client support varies; use the standard skill-folder route when native plugins are unavailable.

## Context and boundaries

Provide your own product documentation, business rules, code or other authorized context. The skills follow applicable project guidance and do not require particular file names. Missing implementation evidence is marked as unknown, not invented.

Discovery is followed by independent PRD review and then engineering design. Product teams decide desired behavior; engineering teams choose implementation. An accepted PRD is not a deployment or runtime-verification result.

The package contains instructions and local development validators only. It has no hooks, telemetry, bundled MCP servers, background processes, or credential requirements. Data handling still depends on the AI host you use. Do not submit private project information in public issues.

## Development

```bash
python -m pip install -r requirements-dev.txt
python scripts/sync_manifests.py --check
python scripts/validate.py
python -m unittest discover -s tests -v
```

`plugin.json` is canonical. Run `python scripts/sync_manifests.py` after changing shared metadata. See [CONTRIBUTING.md](CONTRIBUTING.md) and [manual evaluation scenarios](evals/scenarios.md).

The automated checks validate packaging, not universal model quality. The scenarios are manual regression prompts, not claims of an independent benchmark.

## License

[MIT](LICENSE). Copyright 2026 jikefan. The skills are independently authored; references to other projects do not imply affiliation or bundled third-party code.
