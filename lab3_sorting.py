import random
import time

def make_data() -> dict[str, list[int]]:
    """Генерирует тестовые наборы данных (размер 5000)."""
    random.seed(42)
    base = [random.randint(0, 9999) for _ in range(5000)]
    dups = [random.randint(0, 49) for _ in range(5000)]
    nearly = sorted(base)
    for _ in range(50):
        i = random.randint(0, len(nearly) - 2)
        nearly[i], nearly[i + 1] = nearly[i + 1], nearly[i]
    return {
        "A_random": base,
        "B_sorted": sorted(base),
        "C_reverse": sorted(base, reverse=True),
        "D_nearly": nearly,
        "E_dups": dups,
    }

def bubble_sort(a: list[int]) -> tuple[list[int], int, int]:
    """Базовая пузырьковая сортировка."""
    res = a.copy()
    n, cmp, swp = len(res), 0, 0
    for i in range(n):
        for j in range(n - 1 - i):
            cmp += 1
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swp += 1
    return res, cmp, swp

def bubble_sort_flag(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 1: пузырьковая с флагом раннего выхода."""
    res = a.copy()
    n, cmp, swp = len(res), 0, 0
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            cmp += 1
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swp += 1
                swapped = True
        if not swapped:
            break
    return res, cmp, swp

def bubble_sort_boundary(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 2: пузырьковая с границей последнего обмена."""
    res = a.copy()
    cmp, swp, end = 0, 0, len(res) - 1
    while end > 0:
        last_swap = 0
        for j in range(end):
            cmp += 1
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swp += 1
                last_swap = j
        end = last_swap
    return res, cmp, swp

def shaker_sort(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 3: шейкерная сортировка."""
    res = a.copy()
    cmp, swp, left, right = 0, 0, 0, len(res) - 1
    while left < right:
        for j in range(left, right):
            cmp += 1
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swp += 1
        right -= 1
        for j in range(right, left, -1):
            cmp += 1
            if res[j - 1] > res[j]:
                res[j - 1], res[j] = res[j], res[j - 1]
                swp += 1
        left += 1
    return res, cmp, swp

def counting_sort(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 4: сортировка подсчётом."""
    res = a.copy()
    if not res:
        return res, 0, 0
    s_val, b_val = min(res), max(res)
    counts = [0] * (b_val - s_val + 1)
    for x in res:
        counts[x - s_val] += 1
    idx, writes = 0, 0
    for val, count in enumerate(counts):
        for _ in range(count):
            res[idx] = val + s_val
            idx += 1
            writes += 1
    return res, 0, writes

def merge_sort(a: list[int]) -> tuple[list[int], int, int]:
    """Базовый Merge Sort."""
    res, cmp, mov = a.copy(), 0, 0
    def _merge(low, mid, high):
        nonlocal cmp, mov
        L, R = res[low:mid], res[mid:high]
        lp, rp, k = 0, 0, low
        while lp < len(L) and rp < len(R):
            cmp += 1
            if L[lp] <= R[rp]:
                res[k] = L[lp]; lp += 1
            else:
                res[k] = R[rp]; rp += 1
            k += 1; mov += 1
        for p in range(lp, len(L)):
            res[k] = L[p]; k += 1; mov += 1
        for p in range(rp, len(R)):
            res[k] = R[p]; k += 1; mov += 1
    def _sort(low, high):
        if high - low <= 1: return
        mid = (low + high) // 2
        _sort(low, mid); _sort(mid, high); _merge(low, mid, high)
    _sort(0, len(res))
    return res, cmp, mov

def merge_sort_iter(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 1: итеративный Merge Sort (снизу-вверх)."""
    res, cmp, mov = a.copy(), 0, 0
    width = 1
    n = len(res)
    while width < n:
        for low in range(0, n, 2 * width):
            mid = min(low + width, n)
            high = min(low + 2 * width, n)
            if mid < high:
                L, R = res[low:mid], res[mid:high]
                lp, rp, k = 0, 0, low
                while lp < len(L) and rp < len(R):
                    cmp += 1
                    if L[lp] <= R[rp]:
                        res[k] = L[lp]; lp += 1
                    else:
                        res[k] = R[rp]; rp += 1
                    k += 1; mov += 1
                while lp < len(L):
                    res[k] = L[lp]; lp += 1; k += 1; mov += 1
                while rp < len(R):
                    res[k] = R[rp]; rp += 1; k += 1; mov += 1
        width *= 2
    return res, cmp, mov

def merge_sort_hybrid(a: list[int], threshold: int = 16) -> tuple[list[int], int, int]:
    """Модификация 2: гибридный Merge Sort (с Insertion Sort)."""
    res, cmp, mov = a.copy(), 0, 0
    def _insertion(low, high):
        nonlocal cmp, mov
        for i in range(low + 1, high):
            key = res[i]
            j = i - 1
            while j >= low:
                cmp += 1
                if res[j] > key:
                    res[j + 1] = res[j]; mov += 1; j -= 1
                else: break
            res[j + 1] = key; mov += 1
    def _merge(low, mid, high):
        nonlocal cmp, mov
        L, R = res[low:mid], res[mid:high]
        lp, rp, k = 0, 0, low
        while lp < len(L) and rp < len(R):
            cmp += 1
            if L[lp] <= R[rp]:
                res[k] = L[lp]; lp += 1
            else:
                res[k] = R[rp]; rp += 1
            k += 1; mov += 1
        while lp < len(L):
            res[k] = L[lp]; lp += 1; k += 1; mov += 1
        while rp < len(R):
            res[k] = R[rp]; rp += 1; k += 1; mov += 1
    def _sort(low, high):
        if high - low <= threshold:
            _insertion(low, high)
            return
        mid = (low + high) // 2
        _sort(low, mid); _sort(mid, high); _merge(low, mid, high)
    _sort(0, len(res))
    return res, cmp, mov

def merge_sort_natural(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 3: естественная сортировка слиянием."""
    res, cmp, mov = a.copy(), 0, 0
    n = len(res)
    if n <= 1: return res, 0, 0
    runs, i = [], 0
    while i < n:
        start = i; i += 1
        while i < n:
            cmp += 1
            if res[i - 1] <= res[i]: i += 1
            else: break
        runs.append((start, i))
    while len(runs) > 1:
        new_runs = []
        idx = 0
        while idx < len(runs):
            if idx + 1 < len(runs):
                l1, h1 = runs[idx]
                l2, h2 = runs[idx + 1]
                L, R = res[l1:h1], res[l2:h2]
                lp, rp, k = 0, 0, l1
                while lp < len(L) and rp < len(R):
                    cmp += 1
                    if L[lp] <= R[rp]:
                        res[k] = L[lp]; lp += 1
                    else:
                        res[k] = R[rp]; rp += 1
                    k += 1; mov += 1
                while lp < len(L):
                    res[k] = L[lp]; lp += 1; k += 1; mov += 1
                while rp < len(R):
                    res[k] = R[rp]; rp += 1; k += 1; mov += 1
                new_runs.append((l1, h2)); idx += 2
            else:
                new_runs.append(runs[idx]); idx += 1
        runs = new_runs
    return res, cmp, mov

def merge_sort_skip(a: list[int]) -> tuple[list[int], int, int]:
    """Модификация 4: Merge Sort с пропуском слияния."""
    res, cmp, mov = a.copy(), 0, 0
    def _merge(low, mid, high):
        nonlocal cmp, mov
        L, R = res[low:mid], res[mid:high]
        lp, rp, k = 0, 0, low
        while lp < len(L) and rp < len(R):
            cmp += 1
            if L[lp] <= R[rp]:
                res[k] = L[lp]; lp += 1
            else:
                res[k] = R[rp]; rp += 1
            k += 1; mov += 1
        while lp < len(L):
            res[k] = L[lp]; lp += 1; k += 1; mov += 1
        while rp < len(R):
            res[k] = R[rp]; rp += 1; k += 1; mov += 1
    def _sort(low, high):
        nonlocal cmp
        if high - low <= 1: return
        mid = (low + high) // 2
        _sort(low, mid); _sort(mid, high)
        cmp += 1
        if res[mid - 1] <= res[mid]: return
        _merge(low, mid, high)
    _sort(0, len(res))
    return res, cmp, mov

def measure(fn, data: list[int]) -> tuple[list[int], int, int, float]:
    """Замер времени, сравнений и перемещений."""
    t0 = time.perf_counter()
    res, cmp, mov = fn(data)
    t1 = time.perf_counter()
    return res, cmp, mov, t1 - t0

def print_metrics(label: str, results: dict, base_results: dict = None) -> None:
    """Выводит таблицу сравнения алгоритмов."""
    print()
    print("=" * 78)
    print(f"ТАБЛИЦА. {label}")
    print("=" * 78)
    if base_results is None:
        print(f"{'Набор':10s} {'cmp_count':>14s} {'move_count':>14s} {'time, s':>10s}")
        for k, (cmp, mov, t) in results.items():
            print(f"{k:10s} {cmp:>14d} {mov:>14d} {t:>10.4f}")
    else:
        print(f"{'Набор':10s} {'cmp':>12s} {'mov/swp':>12s} {'time':>9s} | "
              f"{'dcmp':>10s} {'dmov':>10s} {'dtime':>9s}")
        for k, (cmp, mov, t) in results.items():
            bc, bm, bt = base_results[k]
            print(f"{k:10s} {cmp:>12d} {mov:>12d} {t:>9.4f} | "
                  f"{bc - cmp:>10d} {bm - mov:>10d} {bt - t:>9.4f}")

def run_evaluation(mode: str, data: dict[str, list[int]]) -> None:
    """Запуск тестирования выбранного семейства алгоритмов."""
    if mode == "bubble":
        base_fn, label = bubble_sort, "Базовая пузырьковая сортировка"
        mods = [("Mod1 flag", bubble_sort_flag), ("Mod2 boundary", bubble_sort_boundary),
                ("Mod3 shaker", shaker_sort), ("Mod4 counting", counting_sort)]
    else:
        base_fn, label = merge_sort, "Базовый Merge Sort"
        mods = [("Mod1 iter", merge_sort_iter), ("Mod2 hybrid", merge_sort_hybrid),
                ("Mod3 natural", merge_sort_natural), ("Mod4 skip", merge_sort_skip)]
    
    base_res = {}
    for k, arr in data.items():
        res, cmp, mov, t = measure(base_fn, arr)
        assert res == sorted(arr), f"Ошибка сортировки в {k}"
        base_res[k] = (cmp, mov, t)
    print_metrics(label, base_res)
    
    for mod_name, mod_fn in mods:
        m_res = {}
        for k, arr in data.items():
            res, cmp, mov, t = measure(mod_fn, arr)
            m_res[k] = (cmp, mov, t)
        print_metrics(f"{mod_name} vs Базовая", m_res, base_res)

def main():
    print("=== ЛАБОРАТОРНАЯ РАБОТА №3: АЛГОРИТМЫ СОРТИРОВОК ===")
    data = make_data()
    mode = input("Выберите режим [bubble/merge/both]: ").strip().lower()
    if mode not in ("bubble", "merge", "both"):
        mode = "bubble"
    if mode in ("bubble", "both"):
        run_evaluation("bubble", data)
    if mode in ("merge", "both"):
        run_evaluation("merge", data)

if __name__ == "__main__":
    main()