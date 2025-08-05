import json
from pathlib import Path

from .graders import grade_all
from .template import render


class SuiteError(ValueError):
    pass


def load_suite(path):
    try:
        suite = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SuiteError(f"cannot read suite {path}: {exc}") from exc
    if not isinstance(suite, dict) or not isinstance(suite.get("template"), str) or not suite["template"].strip():
        raise SuiteError("suite must contain a non-empty string template")
    cases = suite.get("cases")
    if not isinstance(cases, list) or not cases:
        raise SuiteError("suite must contain at least one case")
    seen = set()
    for case in cases:
        if not isinstance(case, dict) or not str(case.get("id") or "").strip():
            raise SuiteError("each case needs a non-empty id")
        case_id = str(case["id"])
        if case_id in seen:
            raise SuiteError(f"duplicate case id: {case_id}")
        seen.add(case_id)
        if not isinstance(case.get("vars"), dict):
            raise SuiteError(f"case {case_id} needs a vars object")
        if not isinstance(case.get("graders"), list) or not case["graders"]:
            raise SuiteError(f"case {case_id} needs at least one grader")
    return suite


def run_suite(suite, provider):
    results = []
    for case in suite["cases"]:
        prompt = render(suite["template"], case["vars"])
        output = provider.complete(prompt, case)
        grades = grade_all(case["graders"], output)
        results.append({"id": case["id"], "prompt": prompt, "output": output, "grades": grades, "baseline": None, "passed": all(grade["passed"] for grade in grades)})
    summary = {
        "suite": suite.get("name", "unnamed"),
        "cases": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "baseline_checked": False,
    }
    return {"summary": summary, "results": results}
