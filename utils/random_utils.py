import random
import string

def generate_assignment_code():
    """Sử dụng module chuẩn random và string sinh mã bài tập ngẫu nhiên định dạng PY-XXXX"""
    # Tập hợp ký tự bao gồm chữ cái viết hoa và các con số từ 0-9
    character_pool = string.ascii_uppercase + string.digits
    # Lấy ngẫu nhiên ra 4 ký tự ngẫu nhiên từ tập hợp mẫu
    random_suffix = "".join(random.choices(character_pool, k=4))
    return f"PY-{random_suffix}"