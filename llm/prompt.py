def build_refactor_prompt(code: str, language: str) -> str:
    return f"""
You are a senior software engineer.

Review the following {language} code and suggest improvements.
Explain what should be changed and why.
Provide a refactored version.

Code:
{code}

Response:
"""
