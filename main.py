def check_text(s):
    if not isinstance(s, str):
        raise TypeError(f"ожидается строка, получено {type(s).__name__}")


def bold(s: str) -> str:
    check_text(s)
    if len(s) > 4 and s.startswith("**") and s.endswith("**"):
        return f"<strong>{s[2:-2]}</strong>"
    return s


def itallic(s: str) -> str:
    check_text(s)
    if len(s) > 2 and s[0] == "*" and s[-1] == "*" and s[1] != "*" and s[-2] != "*":
        return f"<em>{s[1:-1]}</em>"
    return s
