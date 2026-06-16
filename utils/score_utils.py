def calculate_average(scores):
    """Tính điểm trung bình của học viên, loại bỏ dữ liệu phi số (Bẫy 2 & Bẫy 3)"""
    if not scores:
        return 0.0
        
    valid_scores = []
    for score in scores:
        try:
            # Thử ép kiểu dữ liệu về số thực float
            valid_score = float(score)
            valid_scores.append(valid_score)
        except (ValueError, TypeError):
            # Bỏ qua nếu là chuỗi ký tự không chuyển đổi được hoặc kiểu không hợp lệ
            continue
            
    if not valid_scores:
        return 0.0
        
    return sum(valid_scores) / len(valid_scores)


def classify_student(average):
    """Xếp loại học lực dựa trên điểm số trung bình đầu vào"""
    if average >= 8.0:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"