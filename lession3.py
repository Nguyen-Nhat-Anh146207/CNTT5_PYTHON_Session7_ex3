raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:

    print("""
===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa dữ liệu và in báo cáo
3. Tìm kiếm nhân viên theo mã ID
4. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:

        # Chức năng 1
        case 1:
            print("\nDỮ LIỆU GỐC:")
            print(raw_data)

        # Chức năng 2
        case 2:

            employees = raw_data.split("|")

            print("\n{:<12} {:<20} {:<20} {:<10}".format(
                "ID", "HỌ TÊN", "SỐ ĐIỆN THOẠI", "PHÒNG BAN"
            ))

            print("-" * 70)

            for employee in employees:

                fields = employee.split(";")

                # Chuẩn hóa dữ liệu
                emp_id = fields[0].strip().upper()
                full_name = fields[1].strip().title()

                phone = fields[2].strip()
                phone = phone.replace("-", "")

                department = fields[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    masked_phone = "******" + phone[-4:]
                else:
                    masked_phone = "Invalid Format"

                # In dữ liệu
                print("{:<12} {:<20} {:<20} {:<10}".format(
                    emp_id,
                    full_name,
                    masked_phone,
                    department
                ))

        # Chức năng 3
        case 3:

            search_id = input("Nhập mã nhân viên cần tìm: ")
            search_id = search_id.strip().upper()

            employees = raw_data.split("|")

            found = False

            for employee in employees:

                fields = employee.split(";")

                emp_id = fields[0].strip().upper()
                full_name = fields[1].strip().title()

                phone = fields[2].strip()
                phone = phone.replace("-", "")

                department = fields[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    masked_phone = "******" + phone[-4:]
                else:
                    masked_phone = "Invalid Format"

                # So sánh ID
                if emp_id == search_id:

                    print("\nTHÔNG TIN NHÂN VIÊN")
                    print(f"ID         : {emp_id}")
                    print(f"Họ tên     : {full_name}")
                    print(f"SĐT        : {masked_phone}")
                    print(f"Phòng ban  : {department}")

                    found = True
                    break

            if found == False:
                print("Không tìm thấy nhân viên")

        # Chức năng 4
        case 4:
            print("Thoát chương trình")
            break