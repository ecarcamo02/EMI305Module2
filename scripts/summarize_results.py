#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "data" / "results"
SUMMARIES_DIR = RESULTS_DIR / "summaries"
SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def repo_keys_from_results() -> set[str]:
    keys = set()
    for p in RESULTS_DIR.iterdir():
        if not p.is_file():
            continue
        name = p.name
        # remove known suffixes
        for suf in ("-grype.json", "-grype-raw.json", "-sbom.json", "-codeql.json", "_temp.sarif", "-sbom.json"):
            if name.endswith(suf):
                keys.add(name[: -len(suf)])
                break
        else:
            # also handle files like brokencrystals-demo-codeql.json (pattern -codeql.json)
            if name.endswith(".json"):
                base = name.rsplit(".json", 1)[0]
                # if base contains -grype or -codeql etc, attempt to strip
                parts = base.split("-")
                # heuristic: repo name is everything before the last part if last is a known tag
                if parts and parts[-1] in ("grype", "grype-raw", "sbom", "codeql"):
                    keys.add("-".join(parts[:-1]))
                else:
                    keys.add(base)
    return keys


def summarize_repo(repo: str) -> Dict[str, Any]:
    summary: Dict[str, Any] = {"repo": repo}

    sbom_path = RESULTS_DIR / f"{repo}-sbom.json"
    grype_path = RESULTS_DIR / f"{repo}-grype.json"
    codeql_path = RESULTS_DIR / f"{repo}-codeql.json"

    sbom = load_json(sbom_path) if sbom_path.exists() else None
    grype = load_json(grype_path) if grype_path.exists() else None
    codeql = load_json(codeql_path) if codeql_path.exists() else None

    # SBOM metrics
    if isinstance(sbom, dict):
        artifacts = sbom.get("artifacts") or sbom.get("artifacts", [])
        summary["sbom_packages_count"] = len(artifacts)
        # count types
        types = {}
        for a in artifacts:
            t = a.get("type") or "unknown"
            types[t] = types.get(t, 0) + 1
        summary["sbom_types"] = types
    else:
        summary["sbom_packages_count"] = None
        summary["sbom_types"] = {}

    # Grype metrics
    if isinstance(grype, dict):
        summary["grype_total_vulnerabilities"] = grype.get(
            "total_vulnerabilities") or len(grype.get("vulnerabilities", []))
        summary["grype_by_severity"] = grype.get(
            "vulnerabilities_by_severity", {})
        # top 5 vuln package names
        vulns = grype.get("vulnerabilities", [])
        summary["grype_top_vulnerabilities"] = [
            {"vuln_id": v.get("vuln_id"), "package": v.get("package_name"), "severity": v.get("vuln_severity"), "fix": v.get("fix_version")} for v in vulns[:5]
        ]
    else:
        summary["grype_total_vulnerabilities"] = None
        summary["grype_by_severity"] = {}
        summary["grype_top_vulnerabilities"] = []

    # CodeQL metrics
    if isinstance(codeql, dict):
        summary["codeql_total_issues"] = codeql.get(
            "total_issues") or len(codeql.get("issues", []))
        summary["codeql_by_severity"] = codeql.get("issues_by_severity", {})
        issues = codeql.get("issues", [])
        summary["codeql_top_issues"] = [
            {"rule_id": i.get("rule_id"), "level": i.get("level"), "file": i.get("file"), "message": i.get("message")[:200]} for i in issues[:5]
        ]
    else:
        summary["codeql_total_issues"] = None
        summary["codeql_by_severity"] = {}
        summary["codeql_top_issues"] = []

    return summary


def write_markdown(repo: str, summary: Dict[str, Any]) -> Path:
    out = SUMMARIES_DIR / f"{repo}-summary.md"
    lines = []
    lines.append(f"# Resumen rápido: {repo}\n")

    lines.append("## SBOM (Syft)")
    lines.append(f"- Artifacts/pkgs: {summary.get('sbom_packages_count')}")
    types = summary.get("sbom_types") or {}
    if types:
        for t, c in types.items():
            lines.append(f"  - {t}: {c}")

    lines.append("\n## Vulnerabilidades (Grype)")
    lines.append(f"- Total: {summary.get('grype_total_vulnerabilities')}")
    bysev = summary.get("grype_by_severity", {})
    for s, c in bysev.items():
        lines.append(f"  - {s}: {c}")
    lines.append("\n### Top vulnerabilidades detectadas (dependencias)")
    for v in summary.get("grype_top_vulnerabilities", []):
        lines.append(
            f"- {v.get('vuln_id')} — {v.get('package')} — {v.get('severity')} — fix: {v.get('fix')}")

    lines.append("\n## Vulnerabilidades (CodeQL)")
    lines.append(f"- Total issues: {summary.get('codeql_total_issues')}")
    cb = summary.get("codeql_by_severity", {})
    for k, v in cb.items():
        lines.append(f"  - {k}: {v}")
    lines.append("\n### Top issues de código estático")
    for i in summary.get("codeql_top_issues", []):
        lines.append(
            f"- {i.get('rule_id')} — {i.get('level')} — {i.get('file')} — {i.get('message')}")

    out.write_text("\n".join(lines), encoding="utf-8")
    return out


def main():
    keys = sorted(repo_keys_from_results())
    overall = {"repos": [], "total_repos": len(keys)}
    for repo in keys:
        s = summarize_repo(repo)
        overall["repos"].append(s)
        # write per-repo JSON and MD
        json_path = SUMMARIES_DIR / f"{repo}-summary.json"
        json_path.write_text(json.dumps(
            s, ensure_ascii=False, indent=2), encoding="utf-8")
        md_path = write_markdown(repo, s)
        print(
            f"Wrote summary for {repo}: {json_path.relative_to(PROJECT_ROOT)} , {md_path.relative_to(PROJECT_ROOT)}")

    # write overall summary
    overall_path = SUMMARIES_DIR / "summary.json"
    overall_path.write_text(json.dumps(
        overall, ensure_ascii=False, indent=2), encoding="utf-8")
    overall_md = SUMMARIES_DIR / "summary.md"
    md_lines = ["# Resumen agregado de repositorios\n",
                f"Total repos: {len(keys)}\n"]
    for repo in overall["repos"]:
        md_lines.append(
            f"- {repo['repo']}: grype={repo.get('grype_total_vulnerabilities')} issues={repo.get('codeql_total_issues')} sbom_pkgs={repo.get('sbom_packages_count')}\n")
    overall_md.write_text("\n".join(md_lines), encoding="utf-8")
    print(
        f"Wrote overall summary: {overall_path.relative_to(PROJECT_ROOT)} and {overall_md.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
