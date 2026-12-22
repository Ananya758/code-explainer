import csv
import time

from app import analyse

# (name, line of the planted bug or 0 if correct, the bug, code)
TESTS = [
("sum_list", 3, "skips last item", "def total(a):\n    s = 0\n    for i in range(len(a) - 1):\n        s += a[i]\n    return s"),
("maximum", 2, "wrong for all-negative lists", "def largest(a):\n    best = 0\n    for x in a:\n        if x > best:\n            best = x\n    return best"),
("factorial", 3, "range stops before n", "def fact(n):\n    r = 1\n    for i in range(1, n):\n        r *= i\n    return r"),
("is_even", 2, "returns True for odd", "def is_even(n):\n    return n % 2 == 1"),
("average", 2, "crashes on empty list", "def avg(a):\n    return sum(a) / len(a)"),
("countdown", 4, "infinite loop", "def countdown(n):\n    while n > 0:\n        print(n)\n        n += 1"),
("reverse", 3, "misses first character", "def rev(s):\n    out = ''\n    for i in range(len(s) - 1, 0, -1):\n        out += s[i]\n    return out"),
("default_list", 1, "mutable default argument", "def add(item, bag=[]):\n    bag.append(item)\n    return bag"),
("prime", 2, "1 and below counted as prime", "def is_prime(n):\n    for i in range(2, n):\n        if n % i == 0:\n            return False\n    return True"),
("binary_search", 6, "low never passes mid", "def search(a, t):\n    lo, hi = 0, len(a) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if a[mid] < t:\n            lo = mid\n        elif a[mid] > t:\n            hi = mid - 1\n        else:\n            return mid\n    return -1"),
("fibonacci", 4, "wrong update order", "def fib(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a = b\n        b = a + b\n    return a"),
("vowels", 4, "ignores capitals", "def vowels(s):\n    c = 0\n    for ch in s:\n        if ch in 'aeiou':\n            c += 1\n    return c"),
("remove_evens", 3, "edits list while looping", "def remove_evens(a):\n    for x in a:\n        if x % 2 == 0:\n            a.remove(x)\n    return a"),
("leap_year", 2, "ignores century rule", "def is_leap(y):\n    return y % 4 == 0"),
("grade", 2, "conditions in wrong order", "def grade(m):\n    if m >= 40:\n        return 'C'\n    elif m >= 75:\n        return 'A'\n    return 'F'"),
("power", 2, "wrong starting value", "def power(x, n):\n    r = 0\n    for _ in range(n):\n        r *= x\n    return r"),
("second_largest", 2, "fails with duplicates", "def second(a):\n    return sorted(a)[-2]"),
("matrix", 2, "rows share one list", "def grid(n):\n    g = [[0] * n] * n\n    g[0][0] = 1\n    return g"),
("word_count", 2, "double spaces add words", "def words(s):\n    return len(s.split(' '))"),
("recursion", 2, "no stop for negatives", "def down(n):\n    if n == 0:\n        return 0\n    return down(n - 1)"),
("ok_sum", 0, "none", "def total(a):\n    return sum(a)"),
("ok_even", 0, "none", "def is_even(n):\n    return n % 2 == 0"),
("ok_reverse", 0, "none", "def rev(s):\n    return s[::-1]"),
("ok_leap", 0, "none", "def is_leap(y):\n    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)"),
("ok_max", 0, "none", "def largest(a):\n    return max(a) if a else None"),
]

if __name__ == "__main__":
    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(["name", "bug_line", "planted_bug", "reported"])
        for name, line, bug, code in TESTS:
            for attempt in range(3):
                try:
                    bugs = analyse(code).get("bugs", [])
                    report = " | ".join(f"{b.get('line')}: {b.get('problem')}" for b in bugs) or "none"
                    break
                except Exception as e:
                    report = f"ERROR: {e}"
                    time.sleep(30)
            out.writerow([name, line, bug, report])
            f.flush()
            print(name, "done")
            time.sleep(10)
