#khai báo biến
#xửa lý chuẩn hóa thong tin để gán lại kết quả cho biến 
#Dùng .strip() để xóa khoảng trắng thừa ở hai đầu
#Dùng .title(), .upper(), .lower() để định dạng chữ

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  student01@gmail.com  "

# 2. Xử lý chuẩn hóa
student_name = student_name.strip().title() # chuanar hóa thoong tin họ tên 
student_code = student_code.strip().upper() # chuẩn hóa mã học viên
email = email.strip().lower() # chuẩn hóa email

print("--- THÔNG TIN HỌC VIÊN SAU CHUẨN HÓA ---")
print(f"Họ tên: {student_name}")
print(f"Mã học viên: {student_code}")
print(f"Email: {email}")

#Dùng .strip() để xóa khoảng trắng thừa ở hai đầu
#Dùng .title(), .upper(), .lower() để định dạng chữ
# .strip(): Loại bỏ khoảng trắng thừa ở hai đầu chuỗi
# .title(): Viết hoa chữ cái đầu mỗi từ
# .upper(): Chuyển thành chữ in hoa
# .lower(): Chuyển thành chữ in thường