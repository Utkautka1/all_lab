def print_hall(h: list[list[int]]) -> None:
    """Выводит схему зала с нумерацией рядов и мест."""
    rows, cols = len(h), len(h[0])
    print("     " + "".join(f"{j + 1:3d}" for j in range(cols)))
    for i in range(rows):
        line = f"{i + 1:2d}   "
        for j in range(cols):
            symbol = "X" if h[i][j] == 1 else "."
            line += f"{symbol:>3}"
        print(line)

def print_row_statistics(h: list[list[int]], prices: list[int]) -> tuple[int, int]:
    """Считает и выводит статистику по рядам."""
    total_rev, total_occ = 0, 0
    for i, row in enumerate(h):
        sold = sum(row)
        free = len(row) - sold
        rev = sold * prices[i]
        total_rev += rev
        total_occ += sold
        print(f"Ряд {i + 1}: свободно {free}, выручка {rev} руб.")
    occ_pct = (total_occ / (len(h) * len(h[0]))) * 100
    print(f"Общая выручка: {total_rev} руб.")
    print(f"Процент заполненности зала: {occ_pct:.2f}%")
    return total_rev, total_occ

def analyze_seats_popularity(h: list[list[int]]) -> None:
    """Определяет самые популярные места (столбцы)."""
    cols = len(h[0])
    col_occ = [sum(h[i][j] for i in range(len(h))) for j in range(cols)]
    for j in range(cols):
        print(f"Место {j + 1}: занято {col_occ[j]} раз")
    max_c = max(col_occ)
    popular = [j + 1 for j, v in enumerate(col_occ) if v == max_c]
    if len(popular) == 1:
        print(f"Самый популярный столбец: {popular[0]}")
    else:
        print(f"Самые популярные столбцы: {popular}")

def process_bookings(h: list[list[int]], orders: list[list[int]]) -> None:
    """Обрабатывает заказы на бронирование мест."""
    rows, cols = len(h), len(h[0])
    for user_row, user_seat in orders:
        r, s = user_row - 1, user_seat - 1
        if not (0 <= r < rows and 0 <= s < cols):
            print(f"Заказ ({user_row}, {user_seat}): такого места нет")
        elif h[r][s] == 1:
            print(f"Заказ ({user_row}, {user_seat}): место занято")
        else:
            h[r][s] = 1
            print(f"Заказ ({user_row}, {user_seat}): место забронировано")

def find_company_seats(h: list[list[int]], k: int) -> bool:
    """Ищет k подряд идущих свободных мест в рядах."""
    found_any = False
    cols = len(h[0])
    for i, row in enumerate(h):
        starts = []
        for start in range(cols - k + 1):
            if all(row[start + offset] == 0 for offset in range(k)):
                starts.append(start + 1)
        if starts:
            found_any = True
            print(f"Ряд {i + 1}: стартовые места {starts}")
    if not found_any:
        print(f"Нет рядов с {k} свободными местами подряд")
    return found_any

def find_lonely_seats(h: list[list[int]], prices: list[int]) -> None:
    """Ищет одинокие места (свободное место, зажатое занятыми)."""
    lonely = []
    lost_rev = 0
    cols = len(h[0])
    for i, row in enumerate(h):
        for j in range(cols):
            if row[j] != 0:
                continue
            is_lonely = False
            if j == 0 and cols > 1 and row[1] == 1:
                is_lonely = True
            elif j == cols - 1 and row[cols - 2] == 1:
                is_lonely = True
            elif 0 < j < cols - 1 and row[j - 1] == 1 and row[j + 1] == 1:
                is_lonely = True
            if is_lonely:
                lonely.append((i + 1, j + 1))
                lost_rev += prices[i]
    for r, s in lonely:
        print(f"Одинокое место: ряд {r}, место {s}")
    print(f"Количество одиноких мест: {len(lonely)}")
    print(f"Возможная потерянная выручка: {lost_rev} руб.")

def test_new_halls() -> None:
    """Демонстрирует разницу в способах создания матриц."""
    hall_1 = [[0] * 6 for _ in range(5)]
    hall_1[1][2] = 1
    hall_2 = [[0] * 6] * 5
    hall_2[1][2] = 1
    print("\nЗал, созданный вложенными циклами (hall_1[1][2]=1):")
    print_hall(hall_1)
    print("\nЗал, созданный умножением списка [[0]*6]*5 (hall_2[1][2]=1):")
    print_hall(hall_2)
    print("\nОбъяснение: в hall_1 каждая строка — уникальный список.")
    print("В hall_2 все 5 строк ссылаются на один и тот же объект в памяти.")

def book_best_seat_for_one(h: list[list[int]]) -> None:
    """Бронирует лучшее место для одного (ближайшее к правому нижнему углу)."""
    rows, cols = len(h), len(h[0])
    best_pos, best_dist = None, None
    for i in range(rows):
        for j in range(cols):
            if h[i][j] == 0:
                dist = abs(i - (rows - 1)) + abs(j - (cols - 1))
                if best_dist is None or dist < best_dist:
                    best_dist = dist
                    best_pos = (i, j)
    if best_pos:
        r, s = best_pos
        h[r][s] = 1
        print(f"Лучшее место: ряд {r + 1}, место {s + 1} (расстояние {best_dist})")
        print("Место забронировано.")
    else:
        print("Свободных мест нет.")

def main():
    hall = [
        [0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0],
        [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0],
        [1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0],
        [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
        [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    ]
    prices = [250, 250, 350, 400, 400, 350, 300, 300]
    orders = [[3, 7], [1, 1], [8, 5], [10, 2], [4, 0]]

    print("\n1) Схема зала:")
    print_hall(hall)
    print("\n2) Статистика по рядам:")
    print_row_statistics(hall, prices)
    print("\n3) Статистика по местам:")
    analyze_seats_popularity(hall)
    print("\n4) Бронирование:")
    process_bookings(hall, orders)
    print("\n5) Места для компании (k=4):")
    find_company_seats(hall, 4)
    print("\n6) Одинокие места:")
    find_lonely_seats(hall, prices)
    print("\n7) Сравнение способов создания зала:")
    test_new_halls()
    print("\n8) Итоговая схема зала:")
    print_hall(hall)
    print("\nДополнительное задание:")
    book_best_seat_for_one(hall)

if __name__ == "__main__":
    main()