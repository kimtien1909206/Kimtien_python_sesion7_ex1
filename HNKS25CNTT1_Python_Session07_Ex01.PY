"""
Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
    + vì chuỗi (string) trong python có tính bất biến

Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
    + Vì chỉ gọi  student_name.title() nhưng không gán lại kết quả cho biến nên studen_name vẫn giữ như cũ

Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
    + Vì .upper() cũng trả về chuỗi mới không lưu kết quả nên dữ liệu không thay đổi.

Vì sao email.lower() không làm email chuyển thành chữ thường?
    + Vì .lower() chỉ tạo chuỗi mới viết thường nên k gán lại nên biến email vẫn giữu nguyên

Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
    + Cần gán lại kết quả cho các biến

"""
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)