import time
def loyal_customers(buyers, min_orders):
    normalized = [buyer.strip().upper() for buyer in buyers]
    result = []
    for buyer in normalized:
        if buyer not in result:
            if normalized.count(buyer) >= min_orders:
                result.append(buyer)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    normalized = [buyer.strip().upper() for buyer in buyers]
    normalized.sort()
    result = []
    i = 0
    while i < len(normalized):
        j = i + 1
        while j < len(normalized) and normalized[j] == normalized[i]:
            j += 1
        if j - i >= min_orders:
            result.append(normalized[i])
        i = j
    return result

if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["KH01", "KH01", "kh01 ", "kh01 "], 1),
        (["KH09"] * 3 + ["KH02"] * 3, 2),
        ([" kh03", "KH03 ", "kh03"], 3),
        (["KH01", "KH02"], 2),
        ([], 2)
    ]

    for index, (buyers, min_orders) in enumerate(test_cases, 1):
        expected = [
            ["KH01"],
            ["KH01"],
            ["KH02", "KH09"],
            ["KH03"],
            [],
            []
        ][index - 1]
        result_slow = loyal_customers(buyers, min_orders)
        result_fast = loyal_customers_fast(buyers, min_orders)
        print(f"Test {index}:")
        print("Kết quả đúng:", expected)
        print("Count:", result_slow)
        print("Fast:", result_fast)
        print("Đạt:", result_slow == expected and result_fast == expected)
        print()
    large_buyers = [
        f"KH{i:05d}"
        for i in range(25000)
        for _ in range(2)
    ]
    start = time.perf_counter()
    loyal_customers_fast(large_buyers, 2)
    elapsed = time.perf_counter() - start
    print(f"Thời gian fast với 50.000 đơn: {elapsed:.4f} giây")