import json
from pathlib import Path


class ProviderError(RuntimeError):
    pass


class FixtureProvider:
    def __init__(self, mapping):
        if not isinstance(mapping, dict):
            raise ProviderError("fixture responses must be an object keyed by case id")
        self.mapping = mapping

    @classmethod
    def from_file(cls, path):
        try:
            data = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ProviderError(f"cannot load provider fixture {path}: {exc}") from exc
        return cls(data)

    def complete(self, prompt, case):
        case_id = case["id"]
        if case_id not in self.mapping:
            raise ProviderError(f"no fixture response for case {case_id!r}")
        value = self.mapping[case_id]
        if not isinstance(value, str):
            raise ProviderError(f"fixture response for {case_id!r} must be a string")
        return value


class CallableProvider:
    def __init__(self, fn):
        self.fn = fn

    def complete(self, prompt, case):
        value = self.fn(prompt, case)
        if not isinstance(value, str):
            raise ProviderError(f"provider returned non-string for case {case.get('id')!r}")
        return value
