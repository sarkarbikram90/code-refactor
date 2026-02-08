from utils.constants import MAX_CODE_LENGTH

def validate_code(code: str) -> tuple[bool, str]:
    if not code.strip():
        return False, "Code snippet cannot be empty."

    if len(code) > MAX_CODE_LENGTH:
        return False, f"Code too long. Max allowed length is {MAX_CODE_LENGTH} characters."

    return True, ""
