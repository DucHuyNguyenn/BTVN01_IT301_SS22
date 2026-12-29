# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng cước** | Chọn `1` (`str`) | In 4 bậc cước của loại xe đang chọn (`xe 4 chỗ` hoặc `xe 7 chỗ`), ví dụ:<br>`Bậc 1 (đến 1.0 km): 12.000đ/km`<br>`Bậc 2 (đến 10.0 km): 15.800đ/km`<br>`Bậc 3 (đến 30.0 km): 13.600đ/km`<br>`Bậc 4 (trên 30.0 km): 11.000đ/km` | Không có dữ liệu phụ; luôn hiển thị đúng bảng cước của loại xe hiện tại. |
| **2. Chọn loại xe** (menu phụ) | Chọn `2`, sau đó nhập loại xe: `"4"` hoặc `"7"` (`str`, cho phép khoảng trắng hai đầu) | Cập nhật loại xe đang dùng và in:<br>`Đang tính cho xe 4 chỗ` hoặc `Đang tính cho xe 7 chỗ` | Nhập khác `4` và `7` (ví dụ `5`, `abc`, rỗng): in `Lỗi: Loại xe phải là 4 hoặc 7`, giữ nguyên loại xe cũ và quay lại menu chính. |
| **3. Tính cước một chuyến** | Chọn `3`, sau đó nhập quãng đường (`str`, dạng số thực tối đa 1 chữ số thập phân từ `0.1` đến `999.9`, ví dụ `"12.5"`, `"10"`) | In `<km> \| bậc <b> \| <cước>`, ví dụ:<br>- `12.5` (xe 4 chỗ) -> `12.5 km \| bậc 3 \| 188.200đ`<br>- **Bẫy 1 (đúng ngưỡng):** `10` -> `10.0 km \| bậc 2 \| 154.200đ`; `10.1` -> `10.1 km \| bậc 3 \| 155.560đ`<br>- **Bẫy 3 (cước lũy tiến):** mỗi bậc chỉ tính phần km nằm trong bậc, không nhân toàn bộ quãng đường với giá bậc cuối. | **Bẫy 2 (quãng đường sai):** nhập `0`, `0.0`, `1000`, `12.55`, `1,5`, `-3`, `5.`, `.5`, chữ cái, chuỗi rỗng -> in `Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`, không tính cước. |
| **4. Tính cước nhiều chuyến** | Chọn `4`, sau đó nhập chuỗi các quãng đường cách nhau bằng dấu `;` (`str`, ví dụ `"12.5; 0.8; 31"`, bỏ qua phần rỗng giữa hai dấu `;`) | In lần lượt từng dòng `<km> \| bậc <b> \| <cước>` rồi in dòng tổng:<br>`Tổng <n> chuyến: <tổng cước>`<br>**Bẫy 5 (100.000 chuyến):** xử lý 100.000 chuyến trong dưới 2 giây. | - **Bẫy 4 (một chuyến sai trong danh sách):** ví dụ `"3; 0; 5"` -> chỉ in `Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân`, không in chuyến nào và không in tổng.<br>- **Danh sách rỗng / toàn dấu `;`:** ví dụ `" ; "` -> in `Lỗi: Chưa nhập chuyến nào`. |
| **5. Thoát** | Chọn `5` (`str`) | In `Tạm biệt!` và kết thúc vòng lặp chương trình. | Không có lỗi; thoát an toàn. |
| **Lựa chọn menu sai** | Chuỗi khác `1`..`5` (ví dụ `9`, `a`, rỗng) | *(Không có kết quả nghiệp vụ)* | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính. |

## 2. Luồng chương trình và menu phụ

Chương trình tách làm 2 tầng rõ ràng:
- **Tầng nghiệp vụ (`cuoc_taxi.py`):** gồm `check_car`, `parse_km`, `tier_of`, `fare`, `many_trips` — hoàn toàn không gọi `input()` hay `print()`, mọi dữ liệu sai đều ném `ValueError` với thông báo chính xác.
- **Tầng giao diện CLI (`main.py`):** điều khiển vòng lặp menu, đọc dữ liệu từ bàn phím, bắt `ValueError` để in `Lỗi: <thông báo>` mà không bao giờ làm dừng chương trình.

### Mã giả luồng chính (`main.py`)

```text
Khởi tạo current_car = "4"

Lặp vô hạn:
    In menu chính kèm tên loại xe hiện tại (show_menu(current_car))
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":
        Gọi show_table(current_car)

    Ngược lại nếu choice == "2":  # Menu phụ chọn loại xe
        In menu phụ:
            4. Xe 4 chỗ
            7. Xe 7 chỗ
        Đọc car_input = input("Nhập loại xe (4 hoặc 7): ")
        Thử:
            current_car = check_car(car_input)
            In "Đang tính cho " + NAMES[current_car]
        Nếu lỗi ValueError as err:
            In "Lỗi: " + err  (giữ nguyên current_car cũ)

    Ngược lại nếu choice == "3":  # Tính cước một chuyến
        Đọc km_input = input("Quãng đường (km): ")
        Thử:
            tenths = parse_km(km_input)
            tier = tier_of(tenths)
            trip_fare = fare(current_car, tenths)
            In show_km(tenths) + " | bậc " + (tier + 1) + " | " + money(trip_fare)
        Nếu lỗi ValueError as err:
            In "Lỗi: " + err

    Ngược lại nếu choice == "4":  # Tính cước nhiều chuyến
        Đọc trips_input = input("Nhập các quãng đường (cách nhau bằng dấu ';'): ")
        Thử:
            trip_rows = many_trips(current_car, trips_input)
            # Chỉ in kết quả sau khi toàn bộ danh sách đã được kiểm tra hợp lệ
            total_fare = 0
            Với mỗi (tenths, tier, trip_fare) trong trip_rows:
                In show_km(tenths) + " | bậc " + (tier + 1) + " | " + money(trip_fare)
                total_fare += trip_fare
            In "Tổng " + len(trip_rows) + " chuyến: " + money(total_fare)
        Nếu lỗi ValueError as err:
            In "Lỗi: " + err

    Ngược lại nếu choice == "5":
        In "Tạm biệt!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. bisect_left hay bisect_right: bảng bậc

Với danh sách ngưỡng đã sắp tăng dần `LIMITS = [10, 100, 300]` (tương ứng `1.0 km`, `10.0 km`, `30.0 km` theo đơn vị `0,1 km`):
- **Quy tắc nghiệp vụ ("đến"):** Ngưỡng thuộc **bậc dưới**:
  - Bậc 1 (chỉ số `0`): đến `1.0 km` (`tenths <= 10`)
  - Bậc 2 (chỉ số `1`): trên `1.0 km` đến `10.0 km` (`10 < tenths <= 100`)
  - Bậc 3 (chỉ số `2`): trên `10.0 km` đến `30.0 km` (`100 < tenths <= 300`)
  - Bậc 4 (chỉ số `3`): trên `30.0 km` (`tenths > 300`)

### So sánh `bisect_left` và `bisect_right`

| Quãng đường (km) | `tenths` (0,1 km) | `bisect_left(LIMITS, tenths)` | `bisect_right(LIMITS, tenths)` | Bậc đúng theo quy tắc "đến" |
|---:|---:|---|---|---|
| `1.0` | `10` | `0` (Bậc 1) | `1` (Bậc 2 — **sai**) | `0` (Bậc 1) |
| `1.1` | `11` | `1` (Bậc 2) | `1` (Bậc 2) | `1` (Bậc 2) |
| `10.0` | `100` | `1` (Bậc 2) | `2` (Bậc 3 — **sai**) | `1` (Bậc 2) |
| `10.1` | `101` | `2` (Bậc 3) | `2` (Bậc 3) | `2` (Bậc 3) |
| `30.0` | `300` | `2` (Bậc 3) | `3` (Bậc 4 — **sai**) | `2` (Bậc 3) |
| `30.1` | `301` | `3` (Bậc 4) | `3` (Bậc 4) | `3` (Bậc 4) |

### Kết luận lựa chọn

- **Chọn `bisect_left(LIMITS, tenths)`**.
- **Lý do:** `bisect_left(a, x)` trả về vị trí chèn bên trái nhất sao cho mọi phần tử đứng trước đều nhỏ hơn hẳn `x` (`a[j] < x`) và mọi phần tử từ vị trí đó trở đi đều lớn hơn hoặc bằng `x` (`a[j] >= x`). Do đó, khi `tenths` bằng đúng một giá trị ngưỡng trong `LIMITS` (như `10`, `100`, `300`), `bisect_left` trả về chính chỉ số của ngưỡng đó, giữ chuyến đi ở **bậc dưới**.
- Ngược lại, `bisect_right(a, x)` chèn vào bên phải các phần tử bằng `x` nên khi `tenths == 100` (đúng `10.0 km`), nó trả về `2` (Bậc 3), vi phạm yêu cầu nghiệp vụ.
- Hàm `tier_of(tenths)` chỉ gồm đúng một lệnh `return bisect_left(LIMITS, tenths)`, hoàn toàn không dùng `if`, `for`, hay `while`.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

### Giải thuật tính cước lũy tiến (`fare(car, tenths)`)

1. Lấy bảng đơn giá `rates = RATES[car]` và xác định bậc cuối của chuyến: `tier = tier_of(tenths)`.
2. Khởi tạo `total_fare = 0`, mốc dưới của bậc đang xét `lower_bound = 0`.
3. Với mỗi bậc đã đi trọn vẹn `index` từ `0` đến `tier - 1`:
   - Mốc trên của bậc là `upper_bound = LIMITS[index]`.
   - Phần quãng đường thuộc bậc này là `upper_bound - lower_bound` (đơn vị `0,1 km`).
   - Cộng vào tổng cước: `(upper_bound - lower_bound) * rates[index] // 10`.
   - Cập nhật `lower_bound = upper_bound`.
4. Cộng phần quãng đường nằm trong bậc cuối (`tier`):
   - `total_fare += (tenths - lower_bound) * rates[tier] // 10`.
5. Trả về `total_fare`.

### Chạy tay chuyến `12.5 km` (xe 4 chỗ)

- Dữ liệu vào: `car = "4"`, `text = "12.5"` -> `parse_km("12.5") = 125` (đơn vị `0,1 km`).
- Bảng giá xe 4 chỗ: `rates = [12000, 15800, 13600, 11000]`, `LIMITS = [10, 100, 300]`.
- Tra bậc: `tier = bisect_left([10, 100, 300], 125) = 2` (tức **Bậc 3**).
- Tính lũy tiến từng bậc:
  - **Bậc 1 (`index = 0`, `0` đến `10` tức `1.0 km`):**
    `(10 - 0) * 12000 // 10 = 12.000đ`, cập nhật `lower_bound = 10`, `total_fare = 12.000đ`.
  - **Bậc 2 (`index = 1`, `10` đến `100` tức `9.0 km`):**
    `(100 - 10) * 15800 // 10 = 90 * 15800 // 10 = 142.200đ`, cập nhật `lower_bound = 100`, `total_fare = 12.000 + 142.200 = 154.200đ`.
  - **Bậc 3 (bậc cuối `tier = 2`, phần dư từ `100` đến `125` tức `2.5 km`):**
    `(125 - 100) * 13600 // 10 = 25 * 13600 // 10 = 34.000đ`.
- **Tổng cước:** `12.000 + 142.200 + 34.000 = 188.200đ` -> hiển thị `12.5 km | bậc 3 | 188.200đ`.
- *(Đối chiếu Bẫy 3: nếu tính sai bằng cách nhân cả `12.5 km` với giá bậc 3 `13.600đ/km` sẽ ra `170.000đ`, sai lệch `18.200đ`.)*

### Vì sao lưu quãng đường theo đơn vị `0,1 km` (số nguyên) thay vì số thực (`float`)?

1. **Tránh sai số biểu diễn nhị phân (IEEE 754):** Các số thập phân như `0.1`, `10.1`, `12.5` trong số thực có thể bị sai lệch ở chữ số thập phân rất nhỏ (ví dụ `10.1 - 10.0 = 0.09999999999999964` hoặc `0.1 + 0.2 = 0.30000000000000004`), dễ gây sai lệch khi tính tiền (mất hoặc dư 1 đồng khi ép kiểu `int`).
2. **So sánh ngưỡng chính xác tuyệt đối:** Các mốc biên như `1.0`, `10.0`, `30.0` được so sánh bằng số nguyên (`10`, `100`, `300`), loại bỏ hoàn toàn rủi ro một giá trị lẽ ra bằng ngưỡng bị hiểu nhầm là lớn hơn ngưỡng.
3. **Tính toán nhanh và gọn:** Phép cộng, trừ, nhân, chia nguyên (`// 10`) trên `int` chính xác từng đồng (vì tất cả đơn giá đều chia hết cho 10) và đạt hiệu năng cao khi đối soát 100.000 chuyến.

## 5. Thêm bậc mới; Big-O

### Khi thêm một bậc mới vào bảng cước

Giả sử Vinasun bổ sung thêm một ngưỡng mới ở `50.0 km` (bậc 4: đến `50.0 km`, bậc 5: trên `50.0 km`):

- **Với thiết kế dùng `bisect_left` và bảng dữ liệu (`LIMITS`, `RATES`):**
  - Chỉ cần cập nhật **2 hằng số dữ liệu** trong `cuoc_taxi.py`:
    1. Thêm `500` vào `LIMITS`: `LIMITS = [10, 100, 300, 500]`.
    2. Thêm đơn giá bậc mới vào từng loại xe trong `RATES["4"]` và `RATES["7"]`.
  - **Không cần sửa bất kỳ dòng code logic nào** ở `tier_of`, `fare`, `many_trips` hay `show_table` (vì tất cả đều duyệt linh hoạt theo độ dài của `LIMITS` và `RATES`).
- **So với cách cũ dùng chuỗi `if ... elif`:**
  - Phải sửa lại điều kiện trong chuỗi `if ... elif` của hàm tra bậc, sửa lại nhánh tính tổng cước của từng bậc, và sửa lại cả phần in bảng cước.
  - Dễ phát sinh lỗi biên (nhầm `<` với `<=`) hoặc quên cập nhật đồng bộ giữa bảng giá và công thức tính.

### Độ phức tạp thời gian (Big-O)

Gọi `k = len(LIMITS)` là số ngưỡng phân bậc (hiện tại `k = 3`, số bậc là `k + 1 = 4`) và `n` là số chuyến đi:

- **Tra bậc `tier_of(tenths)`:** dùng `bisect_left` (tìm kiếm nhị phân trên danh sách đã sắp xếp) có độ phức tạp **`O(log k)`**, tốt hơn tìm kiếm tuần tự bằng chuỗi `if ... elif` là `O(k)`. Với `k = 3`, số lần so sánh tối đa chỉ là 2 bước (`O(1)` trong thực tế).
- **Tính cước một chuyến `fare(car, tenths)`:** tra bậc `O(log k)` + cộng dồn tối đa `k` bậc trước đó `O(k)` => tổng **`O(k)`** (với `k` nhỏ cố định là `O(1)`).
- **Tính nhiều chuyến `many_trips(car, text)`:** xử lý từng chuyến trong `n` chuyến, mỗi chuyến tốn `O(k)` => tổng **`O(n * k)`** (tuyến tính **`O(n)`** theo số chuyến khi `k` cố định), đáp ứng thoải mái bài toán đối soát 100.000 chuyến trong dưới 2 giây.
