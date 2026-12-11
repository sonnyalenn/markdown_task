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


MENU = """
1 - преобразовать **текст** в <strong>
2 - преобразовать *текст* в <em>
0 - выход"""


def menu() -> str:
    while True:
        print(MENU)
        choice = input("Выберите пункт: ").strip()
        if choice in ("0", "1", "2"):
            return choice
        print("Нет такого пункта, повторите ввод")


def main():
    actions = {"1": bold, "2": itallic}
    while (choice := menu()) != "0":
        print("Результат:", actions[choice](input("Введите строку: ")))


if __name__ == "__main__":
    main()
