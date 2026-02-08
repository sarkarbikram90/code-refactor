import difflib

def generate_diff(original: str, refactored: str) -> str:
    diff = difflib.unified_diff(
        original.splitlines(),
        refactored.splitlines(),
        lineterm="",
        fromfile="original",
        tofile="refactored",
    )
    return "\n".join(diff)
