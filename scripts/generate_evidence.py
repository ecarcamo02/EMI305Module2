#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "data" / "results"
EVIDENCE_DIR = PROJECT_ROOT / "evidence"
REPOS_JSON = PROJECT_ROOT / "data" / "repos.json"
EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

KNOWN_SEVERITIES = ["critical", "high", "medium", "low"]


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Warning: could not load JSON {path}: {exc}")
        return None


def load_repos_config() -> dict[str, str]:
    data = load_json(REPOS_JSON)
    result: dict[str, str] = {}
    if not isinstance(data, dict):
        return result
    repos = data.get("repositories", [])
    for repo in repos:
        path = repo.get("path")
        if not path:
            continue
        repo_name = Path(path).name
        result[repo_name] = str((PROJECT_ROOT / path).resolve())
    return result


def get_repo_list() -> list[str]:
    return sorted({
        p.name[:-len("-sbom.json")] for p in RESULTS_DIR.glob("*-sbom.json")
    })


def resolve_repo_path(repo: str, repo_paths: dict[str, str]) -> str | None:
    if repo in repo_paths:
        return repo_paths[repo]
    candidate = PROJECT_ROOT / "data" / "repos" / repo
    if candidate.exists() and candidate.is_dir():
        return str(candidate.resolve())
    return None


def severity_key(item: dict[str, Any]) -> int:
    return KNOWN_SEVERITIES.index(item.get("vuln_severity", "low")) if item.get("vuln_severity") in KNOWN_SEVERITIES else len(KNOWN_SEVERITIES)


def read_snippet(file_path: Path, start_line: int, context: int = 2) -> str:
    try:
        lines = file_path.read_text(
            encoding="utf-8", errors="replace").splitlines()
        start = max(start_line - 1 - context, 0)
        end = min(start_line - 1 + context + 1, len(lines))
        snippet_lines = lines[start:end]
        numbered = [f"{i+1+start}: {line}" for i,
                    line in enumerate(snippet_lines)]
        return "\n".join(numbered)
    except Exception as exc:
        return f"Could not read snippet from {file_path}: {exc}"


def safe_relpath(path: Path, base: Path) -> str:
    try:
        return str(path.relative_to(base))
    except Exception:
        return str(path)


def create_repo_evidence(repo: str, repo_path: str, summaries: dict[str, Any]) -> None:
    repo_dir = EVIDENCE_DIR / repo
    repo_dir.mkdir(parents=True, exist_ok=True)

    sbom_path = RESULTS_DIR / f"{repo}-sbom.json"
    grype_path = RESULTS_DIR / f"{repo}-grype.json"
    codeql_path = RESULTS_DIR / f"{repo}-codeql.json"

    sbom = load_json(sbom_path) if sbom_path.exists() else None
    grype = load_json(grype_path) if grype_path.exists() else None
    codeql = load_json(codeql_path) if codeql_path.exists() else None
    repo_root = Path(repo_path)

    index_lines = [f"# Evidencia generada para {repo}", ""]
    index_lines.append("## Archivos generados")
    index_lines.append(f"- `evidence/{repo}/sbom-workflows.md`")
    index_lines.append(f"- `evidence/{repo}/grype-vulnerabilities.md`")
    index_lines.append(f"- `evidence/{repo}/codeql-issues.md`")
    index_lines.append("")

    # SBOM / CI-CD evidence
    sbom_lines = [f"# SBOM y CI/CD detectados en {repo}", ""]
    if isinstance(sbom, dict):
        workflows = []
        artifact_types = sbom.get("artifacts", [])
        for art in artifact_types:
            if isinstance(art, dict) and art.get("type", "").startswith("github-action"):
                workflows.append(art)
        if workflows:
            sbom_lines.append("## Artefactos de GitHub Actions detectados")
            for art in workflows:
                sbom_lines.append(f"- {art.get('name')} ({art.get('type')})")
                metadata = art.get("metadata", {})
                if metadata and metadata.get("value"):
                    sbom_lines.append(f"  - valor: {metadata.get('value')}")
            sbom_lines.append("")
        else:
            sbom_lines.append(
                "No se detectaron artefactos de GitHub Actions en el SBOM.")
            sbom_lines.append("")
    else:
        sbom_lines.append("No se encontró o no se pudo cargar el SBOM.")
        sbom_lines.append("")

    workflows_files = list(repo_root.glob(".github/workflows/**/*.yml")) + \
        list(repo_root.glob(".github/workflows/**/*.yaml"))
    if workflows_files:
        sbom_lines.append(
            "## Archivos de workflow encontrados en el repositorio")
        for wf in sorted(workflows_files):
            sbom_lines.append(f"- `{safe_relpath(wf, repo_root)}`")
        sbom_lines.append("")
    else:
        sbom_lines.append(
            "No se encontraron workflows en `.github/workflows/`.")
        sbom_lines.append("")

    (repo_dir / "sbom-workflows.md").write_text("\n".join(sbom_lines), encoding="utf-8")

    # Grype evidence
    grype_lines = [
        f"# Vulnerabilidades de dependencias detectadas por Grype en {repo}", ""]
    if isinstance(grype, dict):
        matches = grype.get("vulnerabilities", [])
        grype_lines.append(f"Total detectado: {len(matches)}")
        grype_lines.append("")
        top = sorted(matches, key=severity_key)[:15]
        if top:
            grype_lines.append("## Top 15 vulnerabilidades (extracto)")
            for vuln in top:
                grype_lines.append(
                    f"- {vuln.get('vuln_id')} | paquete: {vuln.get('package_name')} | versión: {vuln.get('current_version')} | severidad: {vuln.get('vuln_severity')} | fix: {vuln.get('fix_version')}")
                if vuln.get("message"):
                    grype_lines.append(f"  - mensaje: {vuln.get('message')}")
            grype_lines.append("")
        else:
            grype_lines.append("No se encontraron vulnerabilidades en Grype.")
            grype_lines.append("")
    else:
        grype_lines.append("No se pudo cargar el reporte Grype.")
        grype_lines.append("")
    (repo_dir / "grype-vulnerabilities.md").write_text("\n".join(grype_lines), encoding="utf-8")

    # CodeQL evidence
    codeql_lines = [f"# Issues de CodeQL en {repo}", ""]
    if isinstance(codeql, dict):
        issues = codeql.get("issues", [])
        codeql_lines.append(f"Total issues: {len(issues)}")
        codeql_lines.append("")
        if issues:
            codeql_lines.append("## Top 10 issues de CodeQL (extracto)")
            for issue in issues[:10]:
                file_path = issue.get("file", "unknown")
                region = issue.get("region", {})
                start_line = region.get("startLine")
                codeql_lines.append(
                    f"- rule: {issue.get('rule_id')} | nivel: {issue.get('level')} | archivo: {file_path}")
                if start_line:
                    codeql_lines.append(f"  - línea: {start_line}")
                codeql_lines.append(f"  - mensaje: {issue.get('message')}")
                if file_path and start_line and repo_root.exists():
                    candidate = repo_root / file_path
                    if candidate.exists():
                        snippet = read_snippet(
                            candidate, start_line, context=2)
                        codeql_lines.append("  - snippet:")
                        codeql_lines.extend(
                            [f"    {line}" for line in snippet.splitlines()])
                    else:
                        codeql_lines.append(
                            f"  - snippet: archivo no encontrado: {candidate}")
                codeql_lines.append("")
        else:
            codeql_lines.append("No se encontraron issues en CodeQL.")
    else:
        codeql_lines.append("No se pudo cargar el reporte CodeQL.")
    (repo_dir / "codeql-issues.md").write_text("\n".join(codeql_lines), encoding="utf-8")

    # Evidence index per repo
    evidence_file = repo_dir / "evidence.md"
    evidence_file.write_text("\n".join(index_lines), encoding="utf-8")


def main() -> None:
    repo_paths = load_repos_config()
    summaries = {}

    repo_list = get_repo_list()
    for repo in repo_list:
        repo_path = resolve_repo_path(repo, repo_paths)
        if not repo_path:
            print(
                f"Warning: repo path for {repo} not found in config or data/repos/")
            continue
        create_repo_evidence(repo, repo_path, summaries)

    index_lines = ["# Carpeta evidence", "",
                   "Esta carpeta contiene extractos automáticos de la evidencia obtenida de los resultados.", ""]
    for repo in sorted(repo_list):
        index_lines.append(f"- [{repo}](./{repo}/evidence.md)")
    index_lines.append("")
    index_lines.append("## Uso")
    index_lines.append(
        "1. Abrir el archivo `evidence/<repo>/evidence.md` para acceder a los extractos.")
    index_lines.append(
        "2. Revisar `sbom-workflows.md`, `grype-vulnerabilities.md` y `codeql-issues.md`.")
    (EVIDENCE_DIR / "README.md").write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Generated evidence for {len(repo_list)} repos in {EVIDENCE_DIR}")


if __name__ == "__main__":
    main()
