# ProvSci

English | [简体中文](./README_CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

Auditable scientific-data agent: mine quantitative results from papers and experiment materials, attach fine-grained evidence, replay a whitelist acquisition path, and keep only samples that pass deterministic verification.

![ProvSci Workbench Preview](./docs/assets/preview-workbench.png)

## Quickstart

Python 3.9+ standard library only (no third-party runtime deps).

**Fastest path (recommended):**

```bash
pip install -e .
provsci demo                 # built-in example → ./provsci-demo-output
provsci app                  # local workbench → http://127.0.0.1:4173/product_workspace.html
```

`provsci demo` prints candidate / Gold / Silver / human-review counts and output paths.
`provsci app` serves the bilingual product UI (`EN` / `中文` toggle in the top-right).

**Without installing** (from a clone):

```bash
PYTHONPATH=src python3 -m provsci.cli demo --output work/demo-run
PYTHONPATH=src python3 -m provsci.cli app
# or
./scripts/start_product_app.sh   # macOS / Linux
```

Optional OpenAI-compatible API (empty by default; deterministic pipeline still works):

```bash
cp .env.example .env
# PROVSCI_API_ENABLED / PROVSCI_API_KEY / PROVSCI_API_BASE_URL / PROVSCI_API_MODEL
```

## What it does

- Normalize multi-format inputs into a document package (JSON/CSV/TSV/HTML/Markdown/text/XLSX/JATS, plus a system `pdftotext` PDF baseline).
- Mine table values, text measurements, mean±error expressions, and relation triples.
- Build task/evidence/ResultCard records with a whitelist acquisition path.
- Replay the path after clearing the answer; gate Gold vs Silver / human review.
- Export JSONL/CSV, data cards, review queues, and a local single-user review UI.
- Run literature-level benchmarks, retries, PMC/URL fetch helpers, and optional Docling layout adapter (lazy; not a hard dependency).

Default scenario profile: `scientific_quantitative_result_v1`. This is a v0.3 engineering prototype for auditable data production — not a general scientist agent or science foundation model.

## Architecture

```text
Document package -> Mine candidates -> Build task/evidence/path -> Verify -> Curate Gold/Silver
```

| Path | Role |
| --- | --- |
| `src/provsci/` | Core pipeline, adapters, verifier, CLI, review UI |
| `schemas/` | ResultCard / profile / sample schemas |
| `examples/` | Demo documents and benchmark manifests |
| `scripts/` | Demo, tests, P0/P2, product app, teacher demo |
| `web/` | Local product workbench HTML |
| `docs/` | Research notes, P0 results, demo scripts |

## Important boundaries

- External models (when configured) may write Chinese explanations; they cannot rewrite structured numbers, locators, quality routing, or verifier outcomes.
- Samples without evidence, without an acquisition path, or with `verification.status != pass` cannot enter Gold.
- License fields are required for public/export decisions; NC or unknown licenses stay out of public Gold by design.
- Complex PDF layout parsers are pluggable via `DocumentAdapter`; Docling is optional and raises clearly when missing.

## Checks

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
# or
./scripts/run_tests.sh
```

## License

MIT. See [LICENSE](./LICENSE). Sample/content licenses are tracked separately from code and must be audited before redistribution.
