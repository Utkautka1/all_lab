import math

def get_integer_input(prompt: str) -> int:
    """Запрашивает целое число у пользователя с обработкой ошибок."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: число должно быть целым.")

def get_range() -> tuple[int, int]:
    """Ввод и валидация границ диапазона."""
    left = get_integer_input("Введите нижнюю границу диапазона: ")
    right = get_integer_input("Введите верхнюю границу диапазона: ")
    if left > right:
        left, right = right, left
    return left, right

def get_target_in_range(left: int, right: int) -> int:
    """Запрашивает искомое число строго внутри диапазона."""
    while True:
        x = get_integer_input("Введите искомое число: ")
        if left <= x <= right:
            return x
        print(f"Число должно находиться в диапазоне [{left}, {right}].")

def binary_search_iterative(left: int, right: int, x: int) -> int:
    """Итеративный бинарный поиск с выводом шагов."""
    steps = 0
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        if mid == x:
            print(f"Шаг {steps}, left={left}, right={right}, mid={mid}: {mid} == {x} (найдено)")
            break
        elif mid > x:
            print(f"Шаг {steps}, left={left}, right={right}, mid={mid}: {mid} > {x} (левее)")
            right = mid - 1
        else:
            print(f"Шаг {steps}, left={left}, right={right}, mid={mid}: {mid} < {x} (правее)")
            left = mid + 1
    return steps

def binary_search_recursive(left: int, right: int, x: int, steps: int = 1) -> tuple[int, int]:
    """Рекурсивный бинарный поиск."""
    if left > right:
        return -1, steps
    mid = (left + right) // 2
    print(f"Рекурсия, шаг {steps}: left={left}, right={right}, mid={mid}")
    if mid == x:
        return mid, steps
    elif mid > x:
        return binary_search_recursive(left, mid - 1, x, steps + 1)
    return binary_search_recursive(mid + 1, right, x, steps + 1)

def guess_number_game(left: int, right: int) -> None:
    """Игра 'Угадай число' в заданном диапазоне."""
    print(f"\nЗагадайте число от {left} до {right}. Ответы: 'больше', 'меньше', 'угадал'.")
    steps = 0
    while left <= right:
        steps += 1
        mid = (left + right) // 2
        ans = input(f"Твоё число {mid}? ").strip().lower()
        if ans == "угадал":
            print(f"Угадал число {mid} за {steps} шагов!")
            return
        elif ans == "больше":
            left = mid + 1
        elif ans == "меньше":
            right = mid - 1
        else:
            print("Ответ не понятен (введите: больше / меньше / угадал).")
            steps -= 1
    print("Ответы противоречивы — такого числа нет в диапазоне.")

def linear_search(left: int, right: int, x: int) -> int:
    """Линейный поиск числа в диапазоне."""
    steps = 0
    for value in range(left, right + 1):
        steps += 1
        if value == x:
            break
    return steps

def search_in_sorted_list() -> None:
    """Бинарный поиск по индексам в пользовательском списке."""
    print("\n--- Поиск в произвольном списке ---")
    while True:
        raw = input("Введите отсортированные числа через пробел: ")
        try:
            nums = [int(s) for s in raw.split()]
            if nums == sorted(nums) and nums:
                break
            print("Список должен быть отсортирован и не пуст.")
        except ValueError:
            print("Каждый элемент должен быть целым числом.")
    x = get_integer_input("Введите искомое число: ")
    l, r, steps, found = 0, len(nums) - 1, 0, -1
    while l <= r:
        steps += 1
        m = (l + r) // 2
        if nums[m] == x:
            found = m
            break
        elif nums[m] < x:
            l = m + 1
        else:
            r = m - 1
    print(f"Результат: индекс={found}, шагов={steps}")

def main():
    print("=== ЛАБОРАТОРНАЯ РАБОТА №1: ПОИСК ===")
    left, right = get_range()
    x = get_target_in_range(left, right)
    
    # 1. Итеративный поиск
    print("\n1) Итеративный бинарный поиск:")
    steps = binary_search_iterative(left, right, x)
    num_cnt = right - left + 1
    max_steps = math.ceil(math.log2(num_cnt + 1))
    print(f"Найдено за {steps} шагов (теоретический максимум: {max_steps})")
    
    # 2. Рекурсивный поиск
    print("\n2) Рекурсивный бинарный поиск:")
    res, r_steps = binary_search_recursive(left, right, x)
    print(f"Рекурсивно найдено: {res}, шагов: {r_steps}")
    
    # 3. Линейный поиск
    print("\n3) Линейный поиск:")
    l_steps = linear_search(left, right, x)
    print(f"Линейный поиск нашел {x} за {l_steps} шагов")
    
    # 4. Игра угадайка
    guess_number_game(left, right)
    
    # 5. Поиск в списке
    search_in_sorted_list()

if __name__ == "__main__":
    main()