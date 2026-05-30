students = [
    {"id": "SV001",
     "ten": "Nguyen Van A",
     "diem_toan": 8.5,
     "diem_ly": 7.0,
     "diem_hoa": 9.0,
     "diem_tb": 8.17,
     "xep_loai": "Gioi",
    }
]

def take_avg(sv):
    return sv["diem_tb"]
def take_name(sv):
    return sv["ten"]
while True:
    check_decision = input("==========  Menu chức năng  ==========\n"
                           "1. Hiển thị danh sách sinh viên\n"
                           "2. Thêm mới sinh viên\n"
                           "3. Cập nhật thông tin sinh viên\n"
                           "4. Xoá sinh viên\n"
                           "5. Tìm kiếm sinh viên\n"
                           "6. Sắp xếp danh sách sinh viên\n"
                           "7. Thống kê điểm TB\n"
                           "8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất\n"
                           "9. Phân loại học lực sinh viên\n"
                           "10. Thoát\n"
                           "Lựa chọn của bạn: "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng chọn lại (1-10)")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    print("----  Danh sách học sinh   ----")
                    print("STT | Mã SV | Tên SV             | Điểm toán | Điểm Lý | Điểm Hóa | Điểm TB | Xếp Loại ")
                    for i in students:
                        print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i["diem_toan"]}    |    {i["diem_ly"]}  |   {i['diem_hoa']}   |   {i['diem_tb']}  | {i["xep_loai"]}")
            case 2:
                while True:
                    found = False
                    new_id = input("Nhập vào id của sinh viên mới: ").strip().upper()
                    if new_id == "":
                        print("Không được để trống dữ liệu này")
                    else:
                        for i in students:
                            if new_id == i["id"]:
                                print("Mã sinh viên này đã tồn tại")
                                found = True
                                break
                        if not found:
                            break
                while True:
                    new_name = input("Nhập vào tên sinh viên mới: ").strip().title()
                    if new_name == "":
                        print("Không được để trống dữ liệu này")
                    else:
                        break
                while True:
                    math_point = float(input("Nhập vào điểm toán: "))
                    if math_point < 0 or math_point > 10:
                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                    else:
                        break
                while True:
                    phys_point = float(input("Nhập vào điểm lý: "))
                    if phys_point < 0 or phys_point > 10:
                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                    else:
                        break
                while True:
                    chems_point = float(input("Nhập vào điểm hóa: "))
                    if chems_point < 0 or chems_point > 10:
                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                    else:
                        break
                avg_point = round((math_point+phys_point+chems_point)/3,2)
                if avg_point < 5:
                    ranking = "Yeu"
                elif avg_point < 7:
                    ranking = "Trung Binh"
                elif avg_point < 8:
                    ranking = "Kha"
                elif avg_point < 9:
                    ranking = "Gioi"
                elif avg_point <= 10:
                    ranking = "Xuat Sac"
                students.append({
                    "id": new_id,
                    "ten": new_name,
                    "diem_toan": math_point,
                    "diem_ly": phys_point,
                    "diem_hoa": chems_point,
                    "diem_tb": avg_point,
                    "xep_loai": ranking,
                })
            case 3:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    change_id = input("Nhập vào mã sinh viên cần sửa:").strip().upper()
                    while True:
                        found = False
                        for i in students:
                            if change_id == i["id"]:
                                found = True
                                while True:
                                    math_point = float(input("Nhập vào điểm toán: "))
                                    if math_point < 0 or math_point > 10:
                                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                                    else:
                                        i["diem_toan"] = math_point
                                        break
                                while True:
                                    phys_point = float(input("Nhập vào điểm lý: "))
                                    if phys_point < 0 or phys_point > 10:
                                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                                    else:
                                        i["diem_ly"] = phys_point
                                        break
                                while True:
                                    chems_point = float(input("Nhập vào điểm hóa: "))
                                    if chems_point < 0 or chems_point > 10:
                                        print("Điểm cần phải nằm trong khoảng từ 0-10")
                                    else:
                                        i["diem_hoa"] = chems_point
                                        break
                                avg_point = round((math_point+phys_point+chems_point)/3,2)
                                i["diem_tb"] = avg_point
                                if avg_point < 5:
                                    ranking = "Yeu"
                                    i["xep_loai"] = ranking
                                elif avg_point < 7:
                                    ranking = "Trung Binh"
                                elif avg_point < 8:
                                    ranking = "Kha"
                                    i["xep_loai"] = ranking
                                elif avg_point < 9:
                                    ranking = "Gioi"
                                    i["xep_loai"] = ranking
                                elif avg_point <= 10:
                                    ranking = "Xuat Sac"
                                    i["xep_loai"] = ranking
                        if not found:
                            print("Mã sinh viên không tồn tại")
                            break
                        else:
                            print("Đã sửa thông tin thành công")
                            break            
            case 4:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    while True:
                        found =False
                        del_id = input("Nhập vào mã sinh viên cần xóa: ").strip().upper()
                        for i in students:
                            if del_id == i["id"]:
                                found =True
                                students.pop(students.index(i))
                        if not found:
                            print("Mã sinh viên không tồn tại")
                            break
                        else:
                            print("Đã xóa thành công sinh viên này")
                            break
            case 5:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    while True:
                        found = False
                        find_id = input("Nhập vào id sinh viên cần tìm: ").strip().upper()
                        for i in students:
                            if find_id == i["id"]:
                                found = True
                                print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i["diem_toan"]}    |    {i["diem_ly"]}  |   {i['diem_hoa']}   |   {i['diem_tb']}  | {i["xep_loai"]}")
                        if not found:
                            print("Mã sinh viên không tồn tại")
                            break
                        else:
                            print("Đã tìm thấy thông tin sinh viên")
                            break                   
            case 6:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    while True:
                        check_choice = input("--- Sắp xếp ---\n"
                                            "1. Điểm TB giảm dần\n"
                                            "2. Tên tăng dần\n"
                                            "3. Về menu chính\n"
                                            "Lựa chọn của bạn: "
                                            )
                        if check_choice.isalpha():
                            print("Lựa chọn không hợp lệ chỉ chọn 1-2")
                        else:
                            choice = int(check_choice)
                            match choice:
                                case 1:
                                    base_on_avg_point = sorted(students, key = take_avg,reverse = True)
                                    for i in base_on_avg_point:
                                        print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i["diem_toan"]}    |    {i["diem_ly"]}  |   {i['diem_hoa']}   |   {i['diem_tb']}  | {i["xep_loai"]}")
                                case 2:
                                    base_on_name = sorted(students, key = take_name)
                                    for i in base_on_name:
                                        print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i["diem_toan"]}    |    {i["diem_ly"]}  |   {i['diem_hoa']}   |   {i['diem_tb']}  | {i["xep_loai"]}")
                                case 3:
                                    print("Vè menu chính")
                                    break
                                case _:
                                    print("Lựa chọn không hợp lệ chỉ chọn 1-2")
            case 7:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    count_yeu = 0
                    count_gioi = 0
                    count_kha = 0
                    count_trungbinh = 0
                    count_xuatsac = 0
                    for i in students:
                        if i["xep_loai"] == "Kha":
                            count_kha+=1
                        elif i["xep_loai"] == "Yeu":
                            count_yeu+=1
                        elif i["xep_loai"] == "Trung Binh":
                            count_trungbinh+=1
                        elif i["xep_loai"] == "Gioi":
                            count_gioi +=1
                        elif i["xep_loai"] == "Xuat Sac":
                            count_xuatsac +=1
                    print(f"Số lượng học sinh yếu: {count_yeu}\n"
                        f"Số lượng học sinh trung bình: {count_trungbinh}\n"
                        f"Số lượng học sinh khá: {count_kha}\n"
                        f"Số lượng học sinh giỏi: {count_gioi}\n"
                        f"Số lượng học sinh xuất sắc: {count_xuatsac}" 
                        )
            case 8:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    max = -9**10
                    min = 9**10
                    for i in students:
                        if i["diem_tb"] > max:
                            max = i["diem_tb"]
                            max_value = students.index(i)
                        elif i["diem_tb"] < min: 
                            min = i["diem_tb"]
                            min_value = students.index(i)
                    print("STT | Mã SV | Tên SV             |Điểm TB ")
                    for i in students:
                        if max_value == students.index(i):
                            print("Sinh viên có điểm trung bình cao nhất: ")
                            print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i['diem_tb']}")
                        elif min_value == students.index(i):
                            print("Sinh viên có điểm trung bình thấp nhất: ")
                            print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i['diem_tb']}")
            case 9:
                if len(students)<=0:
                    print("Danh sách học sinh hiện đang trống")
                else:
                    print("STT | Mã SV | Tên SV             | Điểm TB | Xếp Loại ")
                    for i in students:
                        print(f"{students.index(i)+1}   | {i["id"]} | {i["ten"]}      |     {i['diem_tb']}  | {i["xep_loai"]}")
            case 10:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại (1-10)")