def detect_language(language_label: str) -> str:
    return language_label.lower()


def normalize_code(code: str) -> str:
    # Strip excessive whitespace but preserve structure
    lines = [line.rstrip() for line in code.splitlines()]
    return "\n".join(lines)
