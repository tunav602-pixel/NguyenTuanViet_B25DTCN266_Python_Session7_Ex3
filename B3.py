# ========================================== PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP ==========================================
# 1. Phân tích Input/Output:
#    - Input: Chuỗi dữ liệu thô `raw_data` chứa thông tin nhiều nhân viên, phân cách bởi '|'. Mỗi nhân viên gồm 4 trường dữ liệu phân cách bởi ';'.
#    - Lựa chọn menu đầu vào: Số nguyên từ 1 đến 4. Chuỗi tìm kiếm ID nhân viên (chấp nhận chữ thường, khoảng trắng thừa).
#    - Output: Menu tương tác hệ thống. Báo cáo bảng danh sách nhân viên đã được căn lề, chuẩn hóa. Kết quả tìm kiếm nhân viên theo định dạng thẻ hoặc thông báo lỗi.
# 2. Đề xuất giải pháp và xử lý bẫy nghiệp vụ:
#    - Bẫy 1 (Số điện thoại): Sử dụng `.replace("-", "")` để loại bỏ dấu gạch ngang. Dùng `.isdigit()` kiểm tra nếu chứa ký tự chữ hoặc đặc biệt thì gán 'Invalid Format'.
#    - Kỹ thuật che số: Nếu số điện thoại hợp lệ, dùng kỹ thuật cắt chuỗi (Slicing) từ ký tự thứ 6 đến hết `phone[6:]` rồi nối với chuỗi mặt nạ "******".
#    - Bẫy 2 (Tìm kiếm lỗi định dạng): Chuẩn hóa dữ liệu gốc ngay khi xử lý (upper mã NV, title họ tên). Chuỗi đầu vào tìm kiếm `id_input` bắt buộc phải chạy qua `.upper().strip()`.
#    - Bẫy 3 (Sai lựa chọn menu): Bọc toàn bộ logic nhập trong khối `try-except ValueError` để bắt lỗi nhập chữ. Dùng `if choice <= 0 or choice > 4` để chặn khoảng phạm vi số.
# 3. Thiết kế luồng xử lý và Thuật toán (Pseudocode):
#    - Bước 1: Khởi tạo vòng lặp vô hạn `while True` hiển thị menu và nhận `choice` từ người dùng, xử lý ngoại lệ nhập sai ngay tại đầu vòng lặp.
#    - Bước 2: Với `choice == 2`, tiến hành bóc tách chuỗi `raw_data` bằng `.split('|')` rồi dùng vòng lặp con bóc tách tiếp từng trường bằng `.split(';')`.
#    - Bước 3: Thực hiện làm sạch khoảng trắng `.strip()` cho tất cả các trường, chuẩn hóa chữ hoa/chữ thường, xử lý SĐT lỗi và lưu đè lại vào `list_staff`.
#    - Bước 4: In báo cáo ra màn hình bằng kỹ thuật định dạng chuỗi `f-string` căn lề trái với độ rộng cố định: Mã NV (<12), Họ tên (<20), SĐT (<16), Phòng ban (<10).
#    - Bước 5: Với `choice == 3`, kiểm tra nếu `list_staff` rỗng (chưa bấm case 2) thì tự động chạy nền
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

list_staff = []

while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
Mời bạn nhập lựa chọn: """))

        if choice <= 0 or choice > 4:
            print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
            continue  

        match choice:
            case 1: 
                print(f"\nChuỗi dữ liệu gốc:\n{raw_data}\n")
                
            case 2:
                list_staff = raw_data.split("|")
                for i in range(len(list_staff)):
                    list_staff[i] = list_staff[i].split(";")
                    list_staff[i][0] = list_staff[i][0].upper().strip()
                    list_staff[i][1] = list_staff[i][1].strip().title()
                    list_staff[i][3] = list_staff[i][3].strip().upper()

                    phone = list_staff[i][2].strip().replace("-", "")
                    if phone.isdigit():
                        list_staff[i][2] = "******" + phone[6:]
                    else:
                        list_staff[i][2] = "Invalid Format"
                  
                print("\n" + "-"*71)
                print(f"| {'Mã NV':<12} | {'Họ và tên':<20} | {'Số điện thoại':<16} | {'Phòng ban':<10} |")
                print("-"*71)
                for number in range(len(list_staff)):
                    print(f"| {list_staff[number][0]:<12} | {list_staff[number][1]:<20} | {list_staff[number][2]:<16} | {list_staff[number][3]:<10} |")
                print("-"*71 + "\n")
                
            case 3:
                if not list_staff:
                    list_staff = raw_data.split("|")
                    for i in range(len(list_staff)):
                        list_staff[i] = list_staff[i].split(";")
                        list_staff[i][0] = list_staff[i][0].upper().strip()
                        list_staff[i][1] = list_staff[i][1].strip().title()
                        list_staff[i][3] = list_staff[i][3].strip().upper()
                        phone = list_staff[i][2].strip().replace("-", "")
                        if phone.isdigit():
                            list_staff[i][2] = "******" + phone[6:]
                        else:
                            list_staff[i][2] = "Invalid Format"

                id_input = input("Nhập id nhân viên muốn tìm: ").upper().strip()
                is_find = False
                for look in range(len(list_staff)):
                    if list_staff[look][0] == id_input:
                        print("\n=== KẾT QUẢ TÌM KIẾM ===")
                        print(f"{'Mã NV':<12} {'Họ và tên':<20} {'Số điện thoại':<16} {'Phòng ban':<10}")
                        print("-"*65)
                        print(f"{list_staff[look][0]:<12} {list_staff[look][1]:<20} {list_staff[look][2]:<16} {list_staff[look][3]:<10}")
                        print("-"*65 + "\n")
                        is_find = True
                        break
                if not is_find:
                    print(f"\n Không tìm thấy nhân viên nào có mã ID: {id_input}\n")
                    
            case 4:
                print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
                break

    except ValueError:
        print("\nVui lòng nhập một số nguyên hợp lệ.")