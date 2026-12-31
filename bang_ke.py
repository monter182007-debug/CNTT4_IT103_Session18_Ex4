"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    t = office_text.strip()
    if not t.isdigit():
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")
    idx = int(t)
    if idx < 1 or idx > len(offices):
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")
    office_name, parcels = offices[idx - 1]
    code_norm = code.strip().upper()
    if not (len(code_norm) == 6 and code_norm[:2] == "VP" and code_norm[2:].isdigit()):
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")
    for _, rows in offices:
        for _, old_code in rows:
            if old_code == code_norm:
                raise ValueError(f"Mã bưu phẩm đã có: {code_norm}")
    time_norm = check_time(time_text)
    if parcels and time_norm < parcels[-1][0]:
        raise ValueError(f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({parcels[-1][0]})")
    parcels.append((time_norm, code_norm))
    return (code_norm, office_name)


def merge_two(left, right):
    i = 0
    j = 0
    merged = []
    count = 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i][0] <= right[j][0]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return (merged, count)


def merge_all(offices):
    result = []
    total = 0
    for _, parcels in offices:
        result, count = merge_two(result, parcels)
        total += count
    return (result, total)


def in_window(offices, start_text, end_text):
    start = check_time(start_text)
    end = check_time(end_text)
    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")
    rows, _ = merge_all(offices)
    return [item for item in rows if start <= item[0] <= end]