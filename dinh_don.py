"""Tìm đỉnh số đơn trong từng khung k phút để điều phối nhân sự kho Tiki."""


from collections import deque


def window_max_v1(orders, k):
    """Giải pháp 1 (O(n * k)): với mỗi khung, duyệt qua k phần tử để tìm giá trị lớn nhất."""
    if k <= 0 or k > len(orders):
        return []

    result = []
    for i in range(len(orders) - k + 1):
        max_val = orders[i]
        for j in range(i + 1, i + k):
            if orders[j] > max_val:
                max_val = orders[j]
        result.append(max_val)
    return result


def window_max_v2(orders, k):
    """Giải pháp 2 (O(n)): dùng deque lưu chỉ số giảm dần theo giá trị để lấy max ở đầu deque."""
    if k <= 0 or k > len(orders):
        return []

    dq = deque()
    result = []
    for i in range(len(orders)):
        if len(dq) > 0 and dq[0] <= i - k:
            dq.popleft()
        while len(dq) > 0 and orders[dq[-1]] <= orders[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(orders[dq[0]])
    return result


def peak_message(orders, k):
    """Thông báo cho trưởng kho, dùng giải pháp đã chọn."""
    if k <= 0:
        return "Độ dài khung phải lớn hơn 0."
    if k > len(orders):
        return f"Chưa đủ dữ liệu cho khung {k} phút."

    peaks = window_max_v2(orders, k)
    highest = peaks[0]
    best_start = 0
    lowest = peaks[0]
    for i in range(1, len(peaks)):
        if peaks[i] > highest:
            highest = peaks[i]
            best_start = i
        if peaks[i] < lowest:
            lowest = peaks[i]
    return f"Khung {k} phút: đỉnh cao nhất {highest} đơn (khung bắt đầu phút {best_start}), đỉnh thấp nhất {lowest} đơn."


if __name__ == "__main__":
    minutes = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]
    print(window_max_v2(minutes, 3))
    print(peak_message(minutes, 3))
    print(peak_message(minutes, 1))
    print(peak_message(minutes, 11))
    print(peak_message(minutes, 0))
    day = [(m * 37) % 211 for m in range(24 * 60 * 30)]
    print(peak_message(day, 600))
