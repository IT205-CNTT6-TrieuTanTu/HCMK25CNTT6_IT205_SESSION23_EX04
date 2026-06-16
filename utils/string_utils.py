def normalize_student_names(records):
    """Chuẩn hóa chuỗi họ tên: Xóa khoảng trắng thừa, viết hoa chữ cái đầu (Bẫy 1)"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        raw_name = student.get("name", "")
        # Tách từ và nối lại bằng một khoảng trắng đơn độc duy nhất, sau đó định dạng title
        clean_name = " ".join(raw_name.split()).title()
        # Ghi đè lại dữ liệu sạch vào database tạm thời
        student["name"] = clean_name
        print(f"{student['student_id']}: {clean_name}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")