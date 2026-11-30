# === Stage 11: Текстовый поиск ===
# Project: TrailCare
def highlight(text, needle, delimiter="|"):
    """Подсвечивает в строке совпадения needle, не учитывая регистр.

    Возвращает строку, в которой совпадения обёрнуты в delimiter и
    переведены в верхний регистр. Если совпадений нет, возвращает text.
    Перебор выполняется справа налево, чтобы границы совпадений не
    смещались при вложении вхождений.
    """
    if not needle:
        return text

    start = 0
    lower_text = text.lower()
    lower_needle = needle.lower()
    result = []
    last_end = 0

    while True:
        index = lower_text.find(lower_needle, start)
        if index == -1:
            break

        result.append(text[last_end:index])
        result.append(delimiter + text[index:index + len(needle)] + delimiter)
        last_end = index + len(needle)
        start = last_end

    result.append(text[last_end:])
    return "".join(result)


def find_trails(trails, query):
    """Ищет участки, чьё название частично совпадает с query.

    Вернёт список кортежей (участок, подсвеченная_строка) для тех
    участков, где найдено совпадение. Поиск регистронезависимый.
    """
    matches = []
    for trail in trails:
        name = trail.get("название", "")
        if name and highlight(name, query):
            matches.append((trail, highlight(name, query)))
    return matches


def search_trails(trails, query, delimiter="|"):
    """Поиск по названию участка с подсветкой совпадений.

    Выводит построчно найденные участки, помечая их как «Найдено» или
    «Не найдено», если совпадений в выборке нет.
    """
    matches = find_trails(trails, query)
    if not matches:
        print("Не найдено")
        return

    print("Найдено:")
    for trail, highlighted in matches:
        print(f"  {trail.get('название')}")
        print(f"  {highlighted}")


if __name__ == "__main__":
    sample = [
        {"название": "Северная тропа", "длина": 120, "состояние": "хорошо"},
        {"название": "Лесная тропа", "длина": 80, "состояние": "плохо"},
        {"название": "Горная тропа", "длина": 200, "состояние": "средне"},
    ]

    search_trails(sample, "лес")
    search_trails(sample, "Гора")
    search_trails(sample, "река")
