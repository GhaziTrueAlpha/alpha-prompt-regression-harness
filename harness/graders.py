import re


class GraderError(ValueError):
    pass


def _result(name, passed, detail):
    return {"grader": name, "passed": bool(passed), "detail": detail}


def _require_value(spec, kind):
    if "value" not in spec:
        raise GraderError(f"grader {kind!r} requires a value")
    return spec["value"]


def grade_one(spec, output):
    if not isinstance(spec, dict) or "type" not in spec:
        raise GraderError(f"grader must be an object with a type: {spec!r}")
    kind = str(spec["type"]).lower()
    if kind == "contains":
        needle = str(_require_value(spec, kind))
        return _result(kind, needle in output, f"expected to contain {needle!r}")
    if kind == "not_contains":
        needle = str(_require_value(spec, kind))
        return _result(kind, needle not in output, f"must not contain {needle!r}")
    if kind == "exact":
        expected = str(_require_value(spec, kind))
        return _result(kind, output.strip() == expected.strip(), "exact match after strip")
    if kind == "regex":
        pattern = str(spec.get("pattern") if spec.get("pattern") is not None else _require_value(spec, kind))
        try:
            matched = re.search(pattern, output, re.MULTILINE) is not None
        except re.error as exc:
            raise GraderError(f"invalid regex {pattern!r}: {exc}") from exc
        return _result(kind, matched, f"pattern {pattern!r}")
    raise GraderError(f"unknown grader type: {kind!r}")


def grade_all(specs, output):
    if not isinstance(specs, list) or not specs:
        raise GraderError("case must define at least one grader")
    return [grade_one(spec, output) for spec in specs]
