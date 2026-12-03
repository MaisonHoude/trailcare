# === Stage 12: Поиск по нескольким словам ===
# Project: TrailCare
def find_sections(name, exclude=()):
    """Найти участки по нескольким обязательным словам с поддержкой исключений.

    name: строка с обязательными словами, разделёнными пробелами.
    prefix '-' у слова означает, что участки с этим словом исключаются.
    Возвращает список названий подходящих участков.
    """
    tokens = name.split()
    required = set()
    exclude = set(exclude) if exclude else set()
    for token in tokens:
        if token.startswith('-'):
            exclude.add(token[1:].strip().lower())
        else:
            required.add(token.lower())

    def matches(section):
        text = section.get('name', '').lower()
        if required and not all(word in text for word in required):
            return False
        if exclude and any(word in text for word in exclude):
            return False
        return True

    return [name for name in sections if matches(sections[name])]


sections = {
    'Северная тропа': 'лесная 3 км проверена',
    'Песчаная тропа': 'песчаная 2 км завалы не проверена',
    'Горная тропа': 'каменистая 5 км проверена',
    'Речная тропа': 'песчаная 4 км проверена',
}


if __name__ == '__main__':
    print(find_sections('лесная'))
    print(find_sections('песчаная'))
    print(find_sections('лесная -песчаная'))
    print(find_sections('проверена'))
    print(find_sections('проверена -проверена'))
