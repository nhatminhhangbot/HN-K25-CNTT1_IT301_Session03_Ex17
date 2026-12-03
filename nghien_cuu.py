"""Nghiên cứu mở rộng: so sánh generate_codes (đệ quy) với itertools.product + lọc."""

import itertools
import platform
import sys
import timeit
from sinh_ma import clean_chars, generate_codes


def generate_with_product(chars, length):
    """Sinh mọi tổ hợp lặp bằng itertools.product rồi lọc các mã không có hai ký tự cạnh nhau trùng nhau."""
    cleaned = clean_chars(chars)
    if length < 0 or not cleaned:
        return []
    if length == 0:
        return [""]

    result = []
    for tup in itertools.product(cleaned, repeat=length):
        is_valid = True
        for i in range(1, len(tup)):
            if tup[i] == tup[i - 1]:
                is_valid = False
                break
        if is_valid:
            result.append("".join(tup))
    return result


def run_benchmark():
    chars = "0123456789"
    n = len(clean_chars(chars))
    print(
        f"Python {sys.version.split()[0]} | OS: {platform.system()} {platform.release()}")
    print(f"{'Độ dài':<8} | {'Số mã':<8} | {'Giống nhau?':<12} | {'generate_codes (s)':<20} | {'product + lọc (s)':<20} | {'Số bộ product xét'}")
    print("-" * 95)

    for length in (3, 4, 5):
        codes_rec = generate_codes(chars, length)
        codes_prod = generate_with_product(chars, length)
        is_same = codes_rec == codes_prod

        t_rec = timeit.timeit(lambda: generate_codes(
            chars, length), number=10) / 10
        t_prod = timeit.timeit(lambda: generate_with_product(
            chars, length), number=10) / 10
        total_checked = n ** length

        print(f"{length:<8} | {len(codes_rec):<8} | {str(is_same):<12} | {t_rec:<20.6f} | {t_prod:<20.6f} | {total_checked}")


if __name__ == "__main__":
    run_benchmark()
