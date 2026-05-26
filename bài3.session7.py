raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:

    print("\---- HỆ THỐNG QUẢN LÝ NHÂN SỰ ----")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))

    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:

        print("\nDữ liệu gốc:")
        print(raw_data)

    elif choice == 2:

        employees = raw_data.split("|")

        print("\n{:<12} {:<20} {:<20} {:<10}".format(
            "ID", "HỌ TÊN", "SỐ ĐIỆN THOẠI", "PHÒNG BAN"
        ))

        for employee in employees:

            parts = employee.split(";")

            employee_id = parts[0].strip().upper()
            employee_name = parts[1].strip().title()

            phone = parts[2].strip().replace("-", "")

            department = parts[3].strip().upper()

            if phone.isdigit():
                phone = "******" + phone[-4:]

            else:
                phone = "Invalid Format"

            print("{:<12} {:<20} {:<20} {:<10}".format(
                employee_id,
                employee_name,
                phone,
                department
            ))
    elif choice == 3:
        search_id = input("Nhập mã nhân viên cần tìm: ")
        search_id = search_id.strip().upper()
        employees = raw_data.split("|")
        found = False
        for employee in employees:
            parts = employee.split(";")
            employee_id = parts[0].strip().upper()
            employee_name = parts[1].strip().title()
            phone = parts[2].strip().replace("-", "")
            department = parts[3].strip().upper()
            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"
            if employee_id == search_id:
                print("\nThông tin nhân viên:")
                print("ID:", employee_id)
                print("Họ tên:", employee_name)
                print("Số điện thoại:", phone)
                print("Phòng ban:", department)
                found = True
                break
        if not found:
            print("Không tìm thấy nhân viên")
    elif choice == 4:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Dữ liệu được tách bằng split rồi strip từng phần để xóa khoảng trắng dư
# ID và phòng ban được chuyển sang in hoa để đồng bộ dữ liệu
# Số điện thoại được xóa dấu - trước khi kiểm tra hợp lệ
# Nếu số điện thoại chứa ký tự khác số thì báo Invalid Format
# Khi tìm kiếm, hệ thống tự chuẩn hóa mã nhập vào nên nhập thường hay dư khoảng trắng vẫn tìm được
# Dùng try-except để tránh lỗi khi người dùng nhập sai menu