def bold(s: str) -> str:
    if len(s) > 4 and s.startswith("**") and s.endswith("**"):
        return f"<strong>{s[2:-2]}</strong>"
    return s
