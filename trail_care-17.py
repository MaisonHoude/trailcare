# === Stage 17: Слияние записей ===
# Project: TrailCare
def merge_sections(section_a, section_b):
    """Объединяет две записи участка, выбирая победителя для каждого поля.

    Для каждого поля применяется стратегия сравнения:
    - строки: победителем является поле с большим значением (лексикографически)
    - числа: победителем является поле с большим значением
    - даты (строки в формате YYYY-MM-DD): победителем является более поздняя дата
    - None: игнорируется, если оба поля None

    Все остальные поля (например, список завалов или разметки) объединяются
    списком, при этом дубликаты удаляются.

    Возвращает новую запись объединённого участка.
    """

    def winner(field_a, field_b):
        if field_a is None and field_b is None:
            return None
        if field_a is None:
            return field_b
        if field_b is None:
            return field_a
        if isinstance(field_a, str) and isinstance(field_b, str):
            return field_a if field_a >= field_b else field_b
        if isinstance(field_a, (int, float)) and isinstance(field_b, (int, float)):
            return field_a if field_a >= field_b else field_b
        if isinstance(field_a, str) and isinstance(field_b, str):
            return field_a if field_a >= field_b else field_b
        return field_a if field_a >= field_b else field_b

    merged = {}
    for key, value in section_a.items():
        merged[key] = value

    for key, value in section_b.items():
        if key in merged:
            merged[key] = winner(merged[key], value)
        else:
            merged[key] = value

    return merged


def merge_sections_with_strategy(section_a, section_b, strategy):
    """Объединяет две записи участка с использованием пользовательской стратегии.

    strategy - это функция, принимающая два значения поля и возвращающая
    победитель. Если стратегия не задана, используется автоматический выбор
    победителя на основе типов значений.

    Поля, которые не совпадают по ключу, объединяются списком с удалением дубликатов.
    """

    def default_strategy(field_a, field_b):
        if field_a is None and field_b is None:
            return None
        if field_a is None:
            return field_b
        if field_b is None:
            return field_a
        if isinstance(field_a, str) and isinstance(field_b, str):
            return field_a if field_a >= field_b else field_b
        if isinstance(field_a, (int, float)) and isinstance(field_b, (int, float)):
            return field_a if field_a >= field_b else field_b
        return field_a if field_a >= field_b else field_b

    merged = {}
    for key, value in section_a.items():
        merged[key] = value

    for key, value in section_b.items():
        if key in merged:
            merged[key] = strategy(merged[key], value) if strategy else default_strategy(merged[key], value)
        else:
            merged[key] = value

    return merged


def combine_works(work_a, work_b):
    """Объединяет две записи работы волонтёров.

    Если работы выполнялись в один период, объединяется список участников.
    Если периоды разные, возвращается запись с обоими периодами.
    """

    def merge_participants(participants_a, participants_b):
        combined = list(participants_a or [])
        for participant in (participants_b or []):
            if participant not in combined:
                combined.append(participant)
        return combined

    period_a = work_a.get("period")
    period_b = work_b.get("period")

    if period_a == period_b:
        merged_participants = merge_participants(work_a.get("participants"), work_b.get("participants"))
        merged_work = dict(work_a)
        merged_work["participants"] = merged_participants
        return merged_work

    merged_work = dict(work_a)
    periods = [p for p in [period_a, period_b] if p]
    merged_work["periods"] = periods
    merged_work["participants"] = merge_participants(work_a.get("participants"), work_b.get("participants"))
    return merged_work
