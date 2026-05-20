print (" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
total_budget = 0
# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):
    # Khoi tạo chiếc hộp dựng tổng tiền
    print("Đang xử ly nhan vien số", employee_number)
    # Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))

    # Thực hiện thao tác cong don tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print(" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")