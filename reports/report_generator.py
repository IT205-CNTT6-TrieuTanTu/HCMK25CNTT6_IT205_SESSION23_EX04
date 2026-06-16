import datetime
import colorama as color_tool
from utils.score_utils import calculate_average, classify_student

color_tool.init()

def display_student_scores(records):
    """Hiển thị bảng điểm danh sách học viên trực quan (Bẫy 1)"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        scores = student.get("scores", [])
        avg_score = calculate_average(scores)
        classification = classify_student(avg_score)
        
        # Định dạng căn đều tên cột hiển thị biểu diễn dữ liệu đẹp mắt
        name_display = student['name'].ljust(15)
        print(f"{index}. [{student['student_id']}] {name_display} | Điểm: {str(scores).ljust(22)} | ĐTB: {avg_score:.2f} - {classification}")
    print("---------------------------------")


def export_learning_report(records):
    """Tính toán thống kê và trích xuất file báo cáo văn bản kèm màu chữ terminal (Bẫy 1)"""
    if not records:
        # Sử dụng màu đỏ cảnh báo nếu danh sách rỗng
        print(color_tool.Fore.RED + "Hệ thống chưa có dữ liệu sinh viên." + color_tool.Style.RESET_ALL)
        return

    total_students = len(records)
    passed_count = 0
    failed_count = 0

    for student in records:
        avg = calculate_average(student.get("scores", []))
        if avg >= 5.0:
            passed_count += 1
        else:
            failed_count += 1

    file_name = "learning_report.txt"
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Tiến hành ghi file báo cáo hệ thống
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("==================================================\n")
        file.write("             BÁO CÁO KẾT QUẢ HỌC TẬP              \n")
        file.write(f"Thời gian khởi tạo: {current_time}\n")
        file.write("==================================================\n")
        file.write(f"Tổng số sinh viên đăng ký học tập: {total_students}\n")
        file.write(f"Số sinh viên đạt yêu cầu (ĐTB >= 5.0): {passed_count}\n")
        file.write(f"Số sinh viên cần cải thiện (ĐTB < 5.0): {failed_count}\n")
        file.write("==================================================\n")

    # In màn hình console dùng màu xanh lá cây biểu thị thành công
    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_count}")
    print(f"Số sinh viên cần cải thiện: {failed_count}")
    print(color_tool.Fore.GREEN + f">> Đã xuất báo cáo ra file {file_name}" + color_tool.Style.RESET_ALL)