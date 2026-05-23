# Resumen rápido: opencode

## SBOM (Syft)
- Artifacts/pkgs: 80
  - github-action: 80

## Vulnerabilidades (Grype)
- Total: 2
  - critical: 0
  - high: 0
  - medium: 0
  - low: 2

### Top vulnerabilidades detectadas (dependencias)
- GHSA-cxww-7g56-2vh6 — actions/download-artifact — low — fix: N/A
- GHSA-cxww-7g56-2vh6 — actions/download-artifact — low — fix: N/A

## Vulnerabilidades (CodeQL)
- Total issues: 218
  - error: 0
  - warning: 218
  - note: 0

### Top issues de código estático
- js/request-forgery — warning — github/index.ts — The [URL](1) of this request depends on a [user-provided value](2).
- js/request-forgery — warning — packages/opencode/src/cli/cmd/github.ts — The [URL](1) of this request depends on a [user-provided value](2).
- js/double-escaping — warning — packages/ui/src/context/marked.tsx — This replacement may produce '&' characters that are double-unescaped [here](1).
- js/incomplete-sanitization — warning — packages/console/core/script/promote-models.ts — This does not escape backslash characters in the input.
- js/incomplete-sanitization — warning — packages/console/core/script/pull-models.ts — This does not escape backslash characters in the input.