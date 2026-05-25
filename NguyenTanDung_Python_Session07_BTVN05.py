# Phân tích:
# INPUT:
#   - raw_batch (str): chuỗi thô từ máy quét mã vạch
#     Cấu trúc: "MÃ1 ; MÃ2 ; MÃ3 ; ..."  (ngăn cách bởi ";")
#     Mỗi mã chuẩn: [Loại SP]-[Quốc gia]-[Năm SX 2 chữ số]-[Serial]
#     Vấn đề: khoảng trắng thừa, chữ hoa/thường lẫn lộn,
#             serial có thể chứa chữ cái, mã có thể thiếu phần
#   - choice (str): lựa chọn menu người dùng nhập (kỳ vọng "1"–"4")
#   - suffix (str): 2 số cuối serial cần tra cứu (có thể có khoảng trắng)
#
# OUTPUT:
#   - Chức năng 1: in nguyên chuỗi raw_batch
#   - Chức năng 2: bảng MÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI
#                  + tổng kết "X hợp lệ / Y sản phẩm"
#   - Chức năng 3: danh sách sản phẩm khớp đuôi serial hoặc thông báo không tìm thấy
#   - Chức năng 4: "Đóng ca kiểm kho. Chào tạm biệt!" và thoát
#   - Nhập sai menu: "Chức năng không tồn tại, vui lòng nhập số từ 1-4!"
#
# ĐỀ XUẤT GIẢI PHÁP:
#   - Dùng .strip().split(";") để tách các mã trong lô hàng
#   - Mỗi mã: .strip().upper() rồi .split("-") để lấy 4 phần
#   - Kiểm tra len(parts) != 4 -> "Lỗi Định Dạng - Reject"
#   - Kiểm tra serial.isdigit() -> False thì "Lỗi Serial - Reject"
#   - Năm SX: "20" + year_short để chuyển "23" thành "2023"
#   - Tra cứu: input().strip() trước khi so sánh; serial.endswith(suffix)
#   - Chỉ đếm sản phẩm có status == "Pass" vào tổng hợp lệ
#   - Dùng vòng lặp while True + if/elif/else để duy trì menu
#
# PSEUDOCODE:
#   FUNCTION decode_product(raw_code):
#       code  <- raw_code.strip().upper()
#       parts  <- code.split("-")
#       NẾU len(parts) != 4           -> RETURN { status: "Lỗi Định Dạng - Reject" }
#       Gán product_type, country, year_short, serial
#       NẾU NOT serial.isdigit()       -> RETURN { ..., status: "Lỗi Serial - Reject" }
#       year_full <- "20" + year_short
#       RETURN { code, type, country, year_full, serial, status: "Pass" }
#
#   FUNCTION get_all_products():
#       RETURN [decode_product(item) FOR item IN raw_batch.strip().split(";")]
#
#   VÒNG LẶP CHÍNH:
#       Hiển thị menu
#       choice <- input()
#       "1" -> in raw_batch
#       "2" -> lấy danh sách sản phẩm, đếm Pass, in bảng + tổng kết
#       "3" -> suffix <- input().strip()
#             tìm sản phẩm Pass có serial.endswith(suffix)
#             in kết quả hoặc thông báo không tìm thấy
#       "4" -> in lời chào -> break
#       else -> in thông báo lỗi, tiếp tục vòng lặp

# Cấu trúc mã sản phẩm chuẩn: [Loại SP]-[Quốc gia]-[Năm SX]-[Serial]
# Ví dụ: LAP-VN-23-001 -> Laptop, xuất xứ VN, năm 2023, serial 001
# Các sản phẩm trong lô ngăn cách nhau bởi dấu ";"

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "


def decode_product(raw_code):
    """
    Giải mã một mã sản phẩm thô.
    Trả về dict thông tin nếu hợp lệ, hoặc dict với trạng thái lỗi.
    """
    # Xóa khoảng trắng và chuyển về chữ hoa để chuẩn hóa
    code = raw_code.strip().upper()
    parts = code.split("-")

    # Mã chuẩn phải có đúng 4 phần sau khi tách
    if len(parts) != 4:
        return {"code"      :    code,
                "status"    :    "Lỗi Định Dạng - Reject"}

    product_type = parts[0]   # Loại sản phẩm
    country      = parts[1]   # Quốc gia xuất xứ
    year_short   = parts[2]   # Năm sản xuất dạng 2 chữ số
    serial       = parts[3]   # Số serial

    # Bẫy 1: serial chứa chữ cái -> không hợp lệ
    if not serial.isdigit():
        return {
            "code"      :    code,
            "type"      :    product_type,
            "country"   :    country,
            "year"      :    "20" + year_short,
            "serial"    :    serial,
            "status"    :    "Lỗi Serial - Reject"
        }

    # Chuyển năm sản xuất từ dạng 23 thành 2023
    year_full = "20" + year_short

    return {
        "code"      :    code,
        "type"      :    product_type,
        "country"   :    country,
        "year"      :    year_full,
        "serial"    :    serial,
        "status"    :    "Pass"
    }


def get_all_products():
    """Tách và giải mã toàn bộ sản phẩm trong raw_batch."""
    raw_items = raw_batch.strip().split(";")
    return [decode_product(item) for item in raw_items]


def show_menu():
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    print("Nhập lựa chọn của bạn (1-4):", end=" ")


def feature_1():
    # In toàn bộ chuỗi raw_batch để đối chiếu với máy quét
    print("\nChuỗi mã vạch gốc:")
    print(raw_batch)


def feature_2():
    products = get_all_products()
    total = len(products)
    valid_count = sum(1 for p in products if p["status"] == "Pass")

    # In báo cáo dạng bảng căn lề bằng f-string
    print("\n" + "=" * 62)
    print(f"{'MÃ SP':<14} {'XUẤT XỨ':<10} {'NĂM SX':<8} {'SERIAL':<8} {'TRẠNG THÁI'}")
    print("-" * 62)
    for p in products:
        if p["status"] == "Pass":
            print(f"{p['code']:<14} {p['country']:<10} {p['year']:<8} {p['serial']:<8} {p['status']}")
        else:
            # Với sản phẩm lỗi chỉ in mã và trạng thái
            print(f"{p['code']:<14} {'---':<10} {'---':<8} {'---':<8} {p['status']}")
    print("=" * 62)

    # Tổng kết cuối báo cáo
    print(f"\nĐã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total} sản phẩm.")


def feature_3():
    # Bẫy 2: xóa khoảng trắng thừa trước khi tìm kiếm
    suffix = input("\nNhập 2 số cuối của Serial cần tìm: ").strip()
    products = get_all_products()

    found = []
    for p in products:
        # Chỉ tra cứu các sản phẩm có serial hợp lệ (Pass)
        if p["status"] == "Pass" and p["serial"].endswith(suffix):
            found.append(p)

    if found:
        print("\n--- KẾT QUẢ TRA CỨU ---")
        for p in found:
            print(f"Mã SP: {p['code']} | Xuất xứ: {p['country']} | Năm SX: {p['year']} | Serial: {p['serial']}")
    else:
        print("Không tìm thấy sản phẩm phù hợp")


while True:
    show_menu()
    choice = input()

    if choice == "1":
        feature_1()
    elif choice == "2":
        feature_2()
    elif choice == "3":
        feature_3()
    elif choice == "4":
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break
    else:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")