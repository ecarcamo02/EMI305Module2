# Resumen rápido: genai-code-review

## SBOM (Syft)
- Artifacts/pkgs: 5
  - github-action: 2
  - python: 3

## Vulnerabilidades (Grype)
- Total: 3
  - critical: 0
  - high: 0
  - medium: 0
  - low: 3

### Top vulnerabilidades detectadas (dependencias)
- GHSA-9hjg-9r4m-mvj7 — requests — low — fix: N/A
- GHSA-9wx4-h78v-vm56 — requests — low — fix: N/A
- GHSA-gc5v-m9x4-r6x2 — requests — low — fix: N/A

## Vulnerabilidades (CodeQL)
- Total issues: 4
  - error: 0
  - warning: 4
  - note: 0

### Top issues de código estático
- py/unused-import — warning — tests/test_helpers.py — Import of 'logging' is not used.
- py/unused-import — warning — tests/test_main.py — Import of 'logging' is not used.
- py/unused-import — warning — tests/test_main.py — Import of 'analyze_commit_files' is not used.
Import of 'analyze_patch' is not used.
- py/imprecise-assert — warning — tests/test_openai_client.py — assertTrue(a in b) cannot provide an informative message. Using assertIn(a, b) instead will give more informative messages.