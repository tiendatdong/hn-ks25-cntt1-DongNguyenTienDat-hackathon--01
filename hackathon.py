employees = [
    {
        "id": "NV001",
        "name": "Nguyen Van A",
        "salary": 400000,
        "day_work": 25,
        "support_price": 1500000,
        "total_amount": 11500000,
        "type_total": "Khá"
    }
]
def display_employee():
    if len(employees) == 0:
        print("Danh sách nhân viên hiện đang trống")
        return
    print("Thông tin nhân viên là")
    for emp in employees:
        print(f"{emp['id']:<6} | {emp['name']:<15} | {emp['salary']:<13} | {emp['day_work']:<3} | {emp['support_price']:<13} | {emp['total_amount']:<13} | {emp['type_total']:<5}")
def add_employee():
    print("Nhập thông tin nhân viên mới")
    while True: 
        emp_id = input("Mã nhân viên: ").strip().upper()
        if emp_id.isdigit():
            print("Mã nhân viên không phải số")
        elif emp_id == "":
            print("Mã nhân viên không được để trống")
        else:
            break
    while True:
        emp_name = input("Tên nhân viên: ").strip().title()
        if emp_name.isdigit():
            print("Tên nhân viên không phải số")
        elif emp_id == "":
            print("Tên nhân viên không được để trống")
        else:
            break
    while True:
        emp_salary = int(input("Lương nhân viên: "))
        if emp_salary < 0:
            print("Lương phải lớn hơn 0")
        else:
            break
    while True:
        emp_day_work = int(input("Ngày công nhân viên: "))
        if emp_day_work < 0 or emp_day_work > 31:
            print("Ngày công phải trong khoảng từ 0 đến 31")
        else:
            break
    while True:
        emp_support_price = int(input("Hỗ trợ tiền: "))
        if emp_support_price < 0:
            print("Hỗ trợ tiền phải lớn hơn 0")
        else:
            break
    while True:
        emp_total_amount = int(input("Tổng tiền nhân viên: "))
        if emp_total_amount < 0:
            print("Tổng tiền phải lớn hơn 0")
        else:
            break
    if emp_total_amount >= 30000000:
        type_total = "Cao"
    elif emp_total_amount >= 15000000 and emp_total_amount < 30000000:
        type_total = "Khá"
    elif emp_total_amount >= 9000000 and emp_total_amount < 15000000:
        type_total = "Trung bình"
    else:
        type_total = "Thấp"
    employee = {
        "id": emp_id,
        "name": emp_name,
        "salary": emp_salary,
        "day_work": emp_day_work,
        "support_price": emp_support_price,
        "total_amount": emp_total_amount,
        "type_total": type_total
    }
    employees.append(employee)
    print("Thêm mới nhân viên thành công")  
def update_employee():
    em_id = input("Nhập mã nhân viên cần cập nhật: ").strip().upper()
    flag = False
    for emp in employees:
        if emp['id'] == em_id:
            flag = True
            print("Nhập thông tin mới cho nhân viên")
            while True:
                empt_salary = int(input("Lương nhân viên: "))
                if empt_salary < 0:
                    print("Lương phải lớn hơn 0")
                else:
                    break
            while True:
                empt_day_work = int(input("Ngày công nhân viên: "))
                if empt_day_work < 0 or empt_day_work > 31:
                    print("Ngày công phải trong khoảng từ 0 đến 31")
                else:
                    break
            while True:
                empt_support_price = int(input("Hỗ trợ tiền: "))
                if empt_support_price < 0:
                    print("Hỗ trợ tiền phải lớn hơn 0")
                else:
                    break
            while True:
                empt_total_amount = int(input("Tổng tiền nhân viên: "))
                if empt_total_amount < 0:
                    print("Tổng tiền phải lớn hơn 0")
                else:
                    break
            emp['salary'] = empt_salary
            emp['day_work'] = empt_day_work
            emp['support_price'] = empt_support_price
            emp['total_amount'] = empt_total_amount
            break
    if not flag:
        print("Không tìm thấy nhân viên với mã đã nhập")
def delete_employee():
    em_id = input("Nhập mã nhân viên cần xóa: ").strip().upper()
    found = False
    for e in employees:
        if e['id'] == em_id:
            found = True
            break
    if not found:
        print("Không tìm thấy mã nhân viên")
    elif found:
        ask_confirm = input("Bạn có chắc chắn muốn xóa nhân viên này không? (y/n): ").strip().upper()
        if ask_confirm != 'Y':
            print("Hủy xóa nhân viên")
            return
        flag = False
        for emp in employees:
            if emp['id'] == em_id:
                flag = True
                employees.remove(emp)
                print("Xóa nhân viên thành công")
                break
        if not flag:
            print("Không tìm thấy nhân viên với mã đã nhập")
def find_empployee():
    e_id = input("Nhập mã nhân viên cần tìm kiếm: ").strip().upper()
    flag = False
    for em in employees:
        if em['id'] == e_id:
            flag = True
            break
    if not flag:
        print("Không tìm thấy mã nhân viên cần tìm")
    else:
        print("Thông tin nhân viên đó là: ")
        for emp in employees:
            print(f"{emp['id']:<6} | {emp['name']:<15} | {emp['salary']:<13} | {emp['day_work']:<3} | {emp['support_price']:<13} | {emp['total_amount']:<13} | {emp['type_total']:<5}")
def count_type_total():
    count_cao = 0
    count_kha = 0
    count_trung_binh = 0
    count_thap = 0
    for emp in employees:
        if emp['type_total'] == "Cao":
            count_cao += 1
        elif emp['type_total'] == "Khá":
            count_kha += 1
        elif emp['type_total'] == "Trung bình":
            count_trung_binh += 1
        elif emp['type_total'] == "Thấp":
            count_thap += 1
    print(f"Số nhân viên có thu nhập cao: {count_cao}")
    print(f"Số nhân viên có thu nhập khá: {count_kha}")
    print(f"Số nhân viên có thu nhập trung bình: {count_trung_binh}")
    print(f"Số nhân viên có thu nhập thấp: {count_thap}")
def total_amount_auto():
    for emp in employees:
        emp['total_amount'] = emp['salary'] * emp['day_work'] + emp['support_price']
        if emp['total_amount'] >= 30000000:
            emp['type_total'] = "Cao"
        elif emp['total_amount'] >= 15000000 and emp['total_amount'] < 30000000:
            emp['type_total'] = "Khá"
        elif emp['total_amount'] >= 9000000 and emp['total_amount'] < 15000000:
            emp['type_total'] = "Trung bình"
        else:
            emp['type_total'] = "Thấp"
    print("Tính toán tổng tiền và phân loại thu nhập tự động thành công")
while True:
    print("==============================================")
    print("   THÔNG TIN NHÂN SỰ VÀ TÍNH TOÁN TIỀN LƯƠNG  ")
    print("==============================================")
    print("1. Hiển thị danh sách nhân viên")
    print("2. Tiếp nhận thông tin mới")
    print("3. Cập nhật thông tin và ngày công")
    print("4. Xóa nhân viên")
    print("5. Tìm kiếm nhân viên")
    print("6. Thống kê quỹ lương và nhân sự")
    print("7. Phân loại thu nhập tự động")
    print("8. Thoát chương trình")
    try:
        choice = int(input("Nhập lựa chọn của bạn: "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ")
        continue
    if choice == 1:
        display_employee()
    elif choice == 2:
        add_employee()
    elif choice == 3:
        update_employee()
    elif choice == 4:
        delete_employee()
    elif choice == 5:
        find_empployee()
    elif choice == 6:
        count_type_total()
    elif choice == 7:
        total_amount_auto()
    elif choice == 8:
        print("Thoát chương trình....")
        break
        