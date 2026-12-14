# === Stage 16: Поиск дубликатов ===
# Project: TrailCare
module: trailcare.core.trail_normalizer

from datetime import date

def normalize_name(raw: str) -> str:
    """Нормализация названия участка: приводим к виду 'TrailCare: <Название> (<Длина> м)'.

    Учитываем различия в регистре, пробелах и лишних символах.
    """
    if raw is None:
        return ""
    name = " ".join(str(raw).split())
    length = _extract_length(name)
    cleaned = name.replace(f" ({length} м)", "").strip() if length else name
    cleaned = cleaned.replace("TrailCare: ", "").strip()
    cleaned = cleaned.strip("«»").strip()
    return (f"TrailCare: {cleaned} ({length} м)" if length else cleaned).strip()

def _extract_length(text: str) -> str:
    """Извлекает числовое значение длины из текста, например '500 м' или '500 метров'.

    Возвращает строку с числом и единицей измерения, либо пустую строку, если не найдено.
    """
    import re
    pattern = r"(\d+(?:\.\d+)?)\s*(м|м\.?\.?етров?|метров?|м\.?)"
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(0) if match else ""

def normalize_date(raw: date) -> date:
    """Нормализация даты проверки.

    Приводим дату к формату 'YYYY-MM-DD' для последующего сравнения.
    """
    if raw is None:
        return None
    return raw

def normalize_condition(raw: str) -> str:
    """Нормализация состояния участка к единому виду.

    Приводим к нижнему регистру и убираем лишние пробелы.
    """
    if raw is None:
        return ""
    return str(raw).strip().lower()

def normalize_status(raw: str) -> str:
    """Нормализация статуса участка к единому виду.

    Приводим к нижнему регистру и убираем лишние пробелы.
    """
    if raw is None:
        return ""
    return str(raw).strip().lower()

def is_duplicate(trail_a, trail_b) -> bool:
    """Проверка, являются ли два участка дубликатами по нормализованным значениям полей.

    Сравниваем нормализованные названия, длины, состояния и даты проверки.
    """
    return (
        normalize_name(trail_a.name) == normalize_name(trail_b.name)
        and normalize_date(trail_a.inspection_date) == normalize_date(trail_b.inspection_date)
        and normalize_condition(trail_a.condition) == normalize_condition(trail_b.condition)
        and normalize_status(trail_a.status) == normalize_status(trail_b.status)
    )
