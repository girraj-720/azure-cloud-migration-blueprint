"""Enterprise workload discovery, dependency mapping, 6Rs classification, and wave planner."""

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def classify_6rs(workload: dict[str, Any]) -> str:
    """Determine the recommended 6Rs migration disposition from workload attributes."""
    if workload.get("avg_cpu_pct", 0) < 3 and workload.get("active_connections", 0) == 0:
        return "Retire"
    if workload.get("regulatory_pin_onprem", False):
        return "Retain"
    if workload.get("saas_replacement_available", False):
        return "Repurchase"
    if workload.get("cloud_native_refactor", False):
        return "Refactor"
    if workload.get("paas_compatible", False):
        return "Replatform"
    return "Rehost"


def assign_wave(workload: dict[str, Any], disposition: str) -> str:
    """Assign a phased migration wave based on criticality, dependencies, and disposition."""
    if disposition in ("Retire", "Retain"):
        return "Wave-0 (Disposition/Governance)"
    criticality = workload.get("criticality", "Medium").lower()
    deps = len(workload.get("dependencies", []))
    if criticality == "low" and deps <= 1:
        return "Wave-1 (Pilot / Non-Prod)"
    if criticality == "high":
        return "Wave-3 (Mission-Critical)"
    return "Wave-2 (Line-of-Business)"


def build_assessment(workloads: list[dict[str, Any]]) -> dict[str, Any]:
    """Build full 6Rs disposition, dependency map, and wave summary."""
    strategy_counts: dict[str, int] = defaultdict(int)
    wave_plan: dict[str, list[str]] = defaultdict(list)
    dependency_graph: dict[str, list[str]] = {}
    results: list[dict[str, Any]] = []

    for wl in workloads:
        name = wl["name"]
        disposition = classify_6rs(wl)
        wave = assign_wave(wl, disposition)
        deps = wl.get("dependencies", [])

        strategy_counts[disposition] += 1
        wave_plan[wave].append(name)
        dependency_graph[name] = deps

        results.append({
            "name": name,
            "environment": wl.get("environment", "unknown"),
            "criticality": wl.get("criticality", "Medium"),
            "disposition_6r": disposition,
            "assigned_wave": wave,
            "dependencies": deps,
            "target_azure_service": wl.get("target_azure_service", "Azure VM"),
        })

    return {
        "total_workloads": len(workloads),
        "strategy_summary": dict(strategy_counts),
        "wave_plan": dict(wave_plan),
        "dependency_graph": dependency_graph,
        "workloads": results,
    }


def write_markdown_report(assessment: dict[str, Any], output_path: Path) -> None:
    """Render a human-readable Markdown assessment and wave plan report."""
    lines = [
        "# Cloud Migration Assessment & Wave Report",
        "",
        f"- **Total Discovered Workloads:** {assessment['total_workloads']}",
        "",
        "## 6Rs Strategy Distribution",
        "| Strategy | Count |",
        "| --- | --- |",
    ]
    for strategy, count in sorted(assessment["strategy_summary"].items()):
        lines.append(f"| {strategy} | {count} |")

    lines.extend(["", "## Workload Disposition & Wave Assignment", "| Workload | Env | Criticality | 6Rs | Wave | Dependencies |", "| --- | --- | --- | --- | --- | --- |"])
    for item in assessment["workloads"]:
        deps_str = ", ".join(item["dependencies"]) if item["dependencies"] else "None"
        lines.append(
            f"| {item['name']} | {item['environment']} | {item['criticality']} | "
            f"{item['disposition_6r']} | {item['assigned_wave']} | {deps_str} |"
        )

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze workload inventory and generate 6Rs wave plan.")
    parser.add_argument("--input", required=True, help="Path to inventory JSON file.")
    parser.add_argument("--output-dir", default="reports", help="Directory to write JSON and Markdown reports.")
    args = parser.parse_args()

    input_path = Path(args.input)
    payload = json.loads(input_path.read_text(encoding="utf-8"))
    workloads = payload.get("workloads", [])

    assessment = build_assessment(workloads)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "migration-assessment.json").write_text(json.dumps(assessment, indent=2), encoding="utf-8")
    write_markdown_report(assessment, output_dir / "migration-assessment.md")
    print(f"Generated migration assessment for {assessment['total_workloads']} workloads in '{output_dir}'.")


if __name__ == "__main__":
    main()
