# --- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")

name_patient = input("Nhập tên bệnh nhân : ")

# 1. PHÂN TÍCH LỖI:
# - Đặc điểm hàm input(): Trong Python, hàm input() mặc định luôn trả về dữ liệu dưới dạng chuỗi ký tự, bất kể mình có nhập vào là chữ hay là số.
# - Luồng thực thi: Khi điều dưỡng nhập cân nặng là 65.5, hàm input() sẽ nuốt giá trị này và gán thẳng vào biến weight dưới dạng một chuỗi `"65.5"` chứ không phải số thực `65.5`.
# - Nguyên nhân lỗi: Do code cũ lấy trực tiếp giá trị từ input() mà không thực hiện ép kiểu. Hệ thống vẫn in ra màn hình con số 65.5 bình thường nên nhìn qua tưởng đúng, nhưng vì máy không tính toán số học trên chuỗi được.

# 2. SỬA LỖI: Áp dụng ép kiểu dữ liệu bằng hàm float() bọc bên ngoài input()
weight = float(input("Nhập cân nặng bệnh nhân : "))

# --- KIỂM TRA DỮ LIỆU LƯU TRỮ ---
print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
# Sau khi sửa bằng float(), dòng này sẽ trả về đúng định dạng dữ liệu như yêu cầu
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))