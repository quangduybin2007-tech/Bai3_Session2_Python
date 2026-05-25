# =========================================
# HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN TỰ ĐỘNG
# =========================================

print("=" * 55)
print("      HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN")
print("=" * 55)

# =========================================
# KHỐI NHẬP DỮ LIỆU
# =========================================

patient_name = input(
    "Nhập họ tên bệnh nhân (Ví dụ: Nguyen Van A): "
)

patient_age = int(input(
    "Nhập tuổi bệnh nhân (0 - 150): "
))

# =========================================
# KHỐI KIỂM TRA EDGE CASES
# =========================================

# Kiểm tra tên rỗng hoặc toàn khoảng trắng
if patient_name.strip() == "":
    print("\nLỖI: Tên bệnh nhân không hợp lệ!")
    exit()

# Kiểm tra tuổi phi logic
if patient_age < 0 or patient_age > 150:
    print(
        "\nLỖI: Tuổi nằm ngoài phạm vi con người (0-150)!"
    )
    exit()

# =========================================
# KHỐI PHÂN LUỒNG BỆNH NHÂN
# =========================================

if patient_age < 6:
    classification = (
        "ƯU TIÊN: Bệnh nhi - "
        "Chuyển thẳng phòng khám Nhi."
    )

elif patient_age >= 80:
    classification = (
        "ƯU TIÊN: Người cao tuổi - "
        "Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    )

else:
    classification = (
        "KHÁM THƯỜNG: "
        "Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    )

# =========================================
# KHỐI HIỂN THỊ PHIẾU KHÁM
# =========================================

print("\n")
print("=" * 55)
print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("=" * 55)

print(f"Họ tên bệnh nhân : {patient_name}")
print(f"Tuổi bệnh nhân   : {patient_age}")

print("\nKết quả phân luồng:")
print(classification)

print("=" * 55)
print(" Tiếp nhận bệnh nhân thành công!")
print("=" * 55)