"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """Có sẵn. In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """Có sẵn. In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    current_car = "4"

    while True:
        show_menu(current_car)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            # Chức năng 1: Xem bảng cước của loại xe hiện tại
            show_table(current_car)
        elif choice == "2":
            # Chức năng 2: Menu phụ chọn loại xe 4 chỗ hoặc 7 chỗ
            print("Chọn loại xe:")
            print("4. Xe 4 chỗ")
            print("7. Xe 7 chỗ")
            try:
                car_input = input("Nhập loại xe (4 hoặc 7): ")
                current_car = check_car(car_input)
                print(f"Đang tính cho {NAMES[current_car]}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                break
        elif choice == "3":
            # Chức năng 3: Tính cước cho một chuyến đi
            try:
                km_input = input("Quãng đường (km): ")
                tenths = parse_km(km_input)
                tier = tier_of(tenths)
                trip_fare = fare(current_car, tenths)
                print(f"{show_km(tenths)} | bậc {tier + 1} | {money(trip_fare)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                break
        elif choice == "4":
            # Chức năng 4: Tính cước cho nhiều chuyến cách nhau bởi dấu ';'
            try:
                trips_input = input("Nhập các quãng đường (cách nhau bằng dấu ';'): ")
                trip_rows = many_trips(current_car, trips_input)
                total_fare = 0
                for tenths, tier, trip_fare in trip_rows:
                    print(f"{show_km(tenths)} | bậc {tier + 1} | {money(trip_fare)}")
                    total_fare += trip_fare
                print(f"Tổng {len(trip_rows)} chuyến: {money(total_fare)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                break
        elif choice == "5":
            # Chức năng 5: Thoát chương trình
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
