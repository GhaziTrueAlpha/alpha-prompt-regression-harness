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


def load_baseline(path):
    path = Path(path)
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SuiteError(f"cannot read baseline {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise SuiteError("baseline must be a JSON object keyed by case id")
    return data


def write_baseline(path, report):
    payload = {item["id"]: item["output"] for item in report["results"]}
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = target.with_suffix(target.suffix + ".tmp")
    temp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temp.replace(target)


def run_suite(suite, provider, baseline=None):
    results = []
    for case in suite["cases"]:
        prompt = render(suite["template"], case["vars"])
        output = provider.complete(prompt, case)
        grades = grade_all(case["graders"], output)
        graders_ok = all(grade["passed"] for grade in grades)
        baseline_diff = None
        baseline_ok = True
        if baseline is not None:
            if case["id"] not in baseline:
                baseline_ok = False
                baseline_diff = {"status": "missing", "expected": None, "actual": output}
            elif baseline[case["id"]] != output:
                baseline_ok = False
                baseline_diff = {"status": "changed", "expected": baseline[case["id"]], "actual": output}
            else:
                baseline_diff = {"status": "match"}
        results.append({"id": case["id"], "prompt": prompt, "output": output, "grades": grades, "baseline": baseline_diff, "passed": graders_ok and baseline_ok})
    summary = {
        "suite": suite.get("name", "unnamed"),
        "cases": len(results),
        "passed": sum(1 for item in results if item["passed"]),
        "failed": sum(1 for item in results if not item["passed"]),
        "baseline_checked": baseline is not None,
    }
    return {"summary": summary, "results": results}
