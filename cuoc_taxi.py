"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}

KM_ERROR = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
CAR_ERROR = "Loại xe phải là 4 hoặc 7"


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car_code = text.strip()
    if car_code not in RATES:
        raise ValueError(CAR_ERROR)
    return car_code


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError(KM_ERROR)

    # Tách phần nguyên và phần thập phân theo dấu chấm
    if "." in cleaned:
        whole_part, _, frac_part = cleaned.partition(".")
        if (
            not whole_part
            or len(frac_part) != 1
            or not (whole_part.isascii() and whole_part.isdigit())
            or not (frac_part.isascii() and frac_part.isdigit())
        ):
            raise ValueError(KM_ERROR)
        tenths = int(whole_part) * 10 + int(frac_part)
    else:
        if not (cleaned.isascii() and cleaned.isdigit()):
            raise ValueError(KM_ERROR)
        tenths = int(cleaned) * 10

    # Kiểm tra miền giá trị hợp lệ: từ 0.1 km (1) đến 999.9 km (9999)
    if tenths < 1 or tenths > 9999:
        raise ValueError(KM_ERROR)
    return tenths


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    # bisect_left đặt giá trị đúng bằng ngưỡng vào bậc dưới
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    rates = RATES[car]
    tier = tier_of(tenths)
    total_fare = 0
    lower_bound = 0

    # Cộng cước các bậc đã đi trọn vẹn trước bậc cuối
    for index in range(tier):
        upper_bound = LIMITS[index]
        total_fare += (upper_bound - lower_bound) * rates[index] // 10
        lower_bound = upper_bound

    # Cộng phần quãng đường nằm trong bậc cuối
    total_fare += (tenths - lower_bound) * rates[tier] // 10
    return total_fare


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    car_code = check_car(car)
    raw_items = [part.strip() for part in text.split(";") if part.strip()]
    if not raw_items:
        raise ValueError("Chưa nhập chuyến nào")

    trip_rows = []
    for trip_index, item in enumerate(raw_items, start=1):
        try:
            tenths = parse_km(item)
        except ValueError as error:
            raise ValueError(f"Chuyến thứ {trip_index}: {error}") from None
        tier = tier_of(tenths)
        trip_fare = fare(car_code, tenths)
        trip_rows.append((tenths, tier, trip_fare))

    return trip_rows
