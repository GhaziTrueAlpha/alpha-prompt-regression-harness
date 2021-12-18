import re

VAR_RE = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


class TemplateError(ValueError):
    pass


def render(template, variables):
    if not isinstance(template, str) or not template.strip():
        raise TemplateError("prompt template must be a non-empty string")
    if not isinstance(variables, dict):
        raise TemplateError("case vars must be an object")
    missing = sorted({name for name in VAR_RE.findall(template) if name not in variables})
    if missing:
        raise TemplateError("missing template variables: " + ", ".join(missing))

    def replace(match):
        value = variables[match.group(1)]
        if value is None:
            raise TemplateError(f"template variable {match.group(1)} is null")
        return str(value)

    return VAR_RE.sub(replace, template)
