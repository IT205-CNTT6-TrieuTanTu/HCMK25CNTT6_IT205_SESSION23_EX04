from data.student import student_records
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code
import reports.report_generator

def menu():
    print(
        """ 
===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====
1. Xem danh sách sinh viên và điểm trung bình
2. Chuẩn hóa tên sinh viên
3. Sinh mã bài tập ngẫu nhiên
4. Xuất báo cáo học tập
5. Thoát chương trình
====================================================
        """
    )

def main():
    student_records
    while True:
        menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                reports.report_generator.display_student_scores(student_records)
            case "2":
                normalize_student_names(student_records)
            case "3":
                print("\n--- SINH MÃ BÀI TẬP ---")
                code = generate_assignment_code()
                print(f"Mã bài tập của bạn là: {code}")
            case "4":
                reports.report_generator.export_learning_report(student_records)
            case "5":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()