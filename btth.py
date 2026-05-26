branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]

while True:

    print("""===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================""")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            print("\n===== BÁO CÁO DOANH THU TỔNG HỢP =====")

            print(
                f"{'Tên Cơ Sở':<35} | {'Doanh Thu':<15} | {'Trạng Thái':<12}"
            )
            print("-" * 75)

            for i in range(len(branch_names)):
                status = ("Đạt" if target_achieved[i] == True else "Không Đạt")
                print(f"{branch_names[i]:<35} | {daily_revenues[i]:<15,} | {status:<12}")
            print("-" * 75)
            print(f"Tổng doanh thu: {sum(daily_revenues)} VNĐ")

        case "2":
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)

            print("\n===== CHI NHÁNH DOANH THU CAO NHẤT =====")

            print(
                f"{branch_names[max_index]} - {max_revenue} VNĐ"
            )
            print("\n===== CHI NHÁNH DOANH THU THẤP NHẤT =====")
            print(
                f"{branch_names[min_index]} - {min_revenue} VNĐ"
            )

        case "3":
            failed_branches = []

            for i in range(len(target_achieved)):

                if target_achieved[i] == False:

                    failed_branches.append(branch_names[i])

            print("\n===== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU =====")

            if len(failed_branches) == 0:
                print("Không có cơ sở nào không đạt chỉ tiêu.")

            else:
                for branch in failed_branches:
                    print(branch)
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
        case _:
            print("vui lòng nhập lại số từ 1 đến 4!")