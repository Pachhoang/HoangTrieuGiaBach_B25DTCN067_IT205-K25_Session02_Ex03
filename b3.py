name = input("Nhập họ và tên bệnh nhân: ").strip()

if name == "":
    print("LỖI: Tên không hợp lệ!")
    exit()

try:
    age = int(input("Nhập tuổi bệnh nhân: "))

    if age < 0 or age > 150:
        print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
        exit()

    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    
    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print("Họ và tên :", name)
    print("Tuổi       :", age)
    print("Phân luồng :", result)

except ValueError:
    print("LỖI: Tuổi phải là số nguyên hợp lệ!")