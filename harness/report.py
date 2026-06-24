import json


def render_markdown(report):
    summary = report["summary"]
    lines = [
        f"# Prompt Regression Report: {summary['suite']}",
        "",
        f"- Cases: {summary['cases']}",
        f"- Passed: {summary['passed']}",
        f"- Failed: {summary['failed']}",
        f"- Baseline checked: {summary.get('baseline_checked', False)}",
        "",
    ]
    for item in report["results"]:
        status = "PASS" if item["passed"] else "FAIL"
        lines += [f"## [{status}] {item['id']}", "", f"Output: {item['output']}", ""]
        for grade in item["grades"]:
            mark = "ok" if grade["passed"] else "FAIL"
            lines.append(f"- {mark} {grade['grader']}: {grade['detail']}")
        diff = item.get("baseline")
        if diff:
            if diff["status"] == "changed":
                lines.append(f"- baseline: CHANGED (expected {len(diff['expected'])} chars, got {len(diff['actual'])} chars)")
            else:
                lines.append(f"- baseline: {diff['status']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_report(report, fmt="md"):
    if fmt == "json":
        return json.dumps(report, indent=2, sort_keys=True) + "\n"
    return render_markdown(report)
