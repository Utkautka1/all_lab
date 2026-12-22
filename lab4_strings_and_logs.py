def demo_string_basics() -> None:
    """Задания 1-3: базовая работа со строками, срезами и разбиением."""
    print("--- Задание 1-3: Базовые строковые методы ---")
    s = "  Привет, Python!  "
    clear_s = s.strip()
    print(f"Очистка: '{clear_s}', ВЕРХНИЙ: '{clear_s.upper()}', нижний: '{clear_s.lower()}'")
    
    word = "программа"
    print(f"Слово: {word}, первый: {word[0]}, последний: {word[-1]}")
    print(f"Срез [0:3]: {word[0:3]}, Реверс: {word[::-1]}")
    
    fio = "Иванов Иван Иванович"
    parts = fio.split()
    print("Разбиение (split):", parts)
    print("Объединение (join):", " | ".join(parts))

def demo_dictionary_basics() -> None:
    """Задания 4-7: операции со словарями и подсчёт частотности."""
    print("\n--- Задание 4-7: Словари и частотность ---")
    fruits = {"яблоко": 80, "груша": 120}
    fruits["слива"] = 150
    fruits["яблоко"] = 90
    del fruits["груша"]
    print("Каталог фруктов:", fruits)
    
    student = {"name": "Аня", "group": "ИВТ-21"}
    print(f"Имя: {student.get('name', 'не указан')}, Возраст: {student.get('age', 'не указан')}")
    print(f"Есть group?: {'group' in student}")
    
    grades = {"Аня": 85, "Борис": 54, "Вера": 91}
    print("Успешные студенты (>=60):")
    for k, v in grades.items():
        if v >= 60:
            print(f"  {k}: {v}")
            
    cities = "москва казань москва".split()
    freq = {}
    for c in cities:
        freq[c] = freq.get(c, 0) + 1
    print("Частота городов:", freq)

def parse_log_line(line: str) -> tuple | None:
    """Парсинг одной строки лога на IP, статус, путь и размер."""
    line = line.strip()
    if not line:
        return None
    sp1 = line.find(" ")
    if sp1 == -1:
        return None
    ip = line[:sp1]
    
    l_br = line.find("[", sp1)
    r_br = line.find("]", l_br + 1) if l_br != -1 else -1
    if l_br == -1 or r_br == -1:
        return None
        
    q1 = line.find('"', r_br + 1)
    q2 = line.find('"', q1 + 1) if q1 != -1 else -1
    if q1 == -1 or q2 == -1:
        return None
    req = line[q1 + 1:q2]
    
    tail = line[q2 + 1:].strip().split(maxsplit=2)
    if len(tail) < 2:
        return None
    status, size_raw = tail[0], tail[1]
    try:
        size = int(size_raw)
    except ValueError:
        size = 0
        
    req_parts = req.split()
    path = req_parts[1] if len(req_parts) >= 2 else "-"
    return ip, status, path, size

def process_logs_data(lines) -> tuple[dict, dict, dict, int, int]:
    """Агрегирует статистику по строкам логов."""
    ip_c, status_c, path_c = {}, {}, {}
    total_size, total_reqs = 0, 0
    for line in lines:
        parsed = parse_log_line(line)
        if parsed is None:
            continue
        ip, status, path, size = parsed
        ip_c[ip] = ip_c.get(ip, 0) + 1
        status_c[status] = status_c.get(status, 0) + 1
        path_c[path] = path_c.get(path, 0) + 1
        total_size += size
        total_reqs += 1
    return ip_c, status_c, path_c, total_size, total_reqs

def print_top_stats(counter: dict, label: str, top_n: int, total: int, show_pct: bool = True) -> None:
    """Выводит топ-N элементов счетчика."""
    print(f"\n{label}:")
    sorted_items = sorted(counter.items(), key=lambda x: (-x[1], x[0]))[:top_n]
    for k, count in sorted_items:
        if show_pct and total > 0:
            pct = (count / total) * 100
            print(f"  {k} – {count} запросов ({pct:.1f}%)")
        else:
            print(f"  {k} – {count} запросов")

def run_log_parser_demo() -> None:
    """Задание 8: Демонстрация работы парсера логов."""
    print("\n--- Задание 8: Парсер логов (тестовые данные) ---")
    sample_logs = [
        '192.168.1.1 - - [22/Dec/2026:10:00:01 +0300] "GET /index.html HTTP/1.1" 200 1024',
        '192.168.1.2 - - [22/Dec/2026:10:00:02 +0300] "GET /index.html HTTP/1.1" 200 1024',
        '192.168.1.1 - - [22/Dec/2026:10:00:03 +0300] "GET /about.html HTTP/1.1" 200 512',
        '192.168.1.3 - - [22/Dec/2026:10:00:04 +0300] "POST /login HTTP/1.1" 401 256',
        '192.168.1.1 - - [22/Dec/2026:10:00:05 +0300] "GET /index.html HTTP/1.1" 200 1024',
    ]
    ip_c, st_c, path_c, total_sz, total_rq = process_logs_data(sample_logs)
    print_top_stats(ip_c, "Топ IP-адресов", 5, total_rq)
    print_top_stats(st_c, "Статус-коды", 5, total_rq)
    print_top_stats(path_c, "Популярные пути", 3, total_rq, show_pct=False)
    print(f"\nОбщий размер ответа: {total_sz} байт")

def main():
    print("=== ЛАБОРАТОРНАЯ РАБОТА №4: СТРОКИ, СЛОВАРИ И ПАРСИНГ ЛОГОВ ===")
    demo_string_basics()
    demo_dictionary_basics()
    run_log_parser_demo()

if __name__ == "__main__":
    main()