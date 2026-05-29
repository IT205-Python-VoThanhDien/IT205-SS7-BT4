

# Xử lý Bẫy 1: Số lượng phiếu không hợp lệ (Dùng try-except để bắt lỗi nhập chữ thay vì số)
try:
    num_tickets = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))

    if num_tickets <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
    else:
        # Vòng lặp xử lý từng phiếu
        for i in range(num_tickets):
            raw_data = input(f"\nNhập thông tin phiếu đăng ký thứ {i + 1}: ")

            # Tách chuỗi dữ liệu
            parts = raw_data.split('|')

            # Xử lý Bẫy 2: Không đủ 4 phần dữ liệu
            if len(parts) != 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue  # Bỏ qua các lệnh bên dưới, chuyển sang lần lặp tiếp theo

            # Trích xuất và chuẩn hoá dữ liệu cơ bản
            student_name = parts[0].strip().title()
            course_name = parts[1].strip().title()
            student_id = parts[2].strip().upper()
            email = parts[3].strip().lower()

            # Xử lý Bẫy 3: Email không chứa ký tự @
            if "@" not in email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue

            # Xử lý Bẫy 4: Mã học viên quá ngắn (nhỏ hơn 5 ký tự)
            if len(student_id) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue

            # Xử lý chuỗi tạo Mã xác nhận (VD: Python Basic -> PYTHON-BASIC)
            course_code = course_name.upper().replace(" ", "-")
            confirmation_code = f"{student_id}_{course_code}"

            # In kết quả nếu vượt qua tất cả các bẫy
            print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {student_name}")
            print(f"Khóa học: {course_name}")
            print(f"Mã học viên: {student_id}")
            print(f"Email: {email}")
            print(f"Mã xác nhận: {confirmation_code}")

except ValueError:
    print("Số lượng phiếu đăng ký không hợp lệ")