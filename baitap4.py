# Dữ liệu Mock data ban đầu của hệ thống
student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

# ==============================================================================
# HÀM PHỤ TRỢ (HELPER FUNCTIONS) - KHÔNG DÙNG TRY-EXCEPT
# ==============================================================================

def calculate_average(student):
    """Tính điểm trung bình Toán, Lý, Hóa của một sinh viên."""
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def validate_score_input(score_str):
    """
    Kiểm tra điểm số nhập vào có hợp lệ hay không (phải từ 0 đến 10).
    Trả về giá trị float nếu hợp lệ, ngược lại trả về None.
    """
    score_str = score_str.strip()
    if not score_str:
        return None
    
    # Kiểm tra cấu trúc số thực (loại bỏ tối đa 1 dấu chấm thập phân)
    if score_str.replace('.', '', 1).isdigit():
        score = float(score_str)
        if 0 <= score <= 10:
            return score
    return None

# ==============================================================================
# HÀM CHỨC NĂNG NGHIỆP VỤ (MAIN FUNCTIONS)
# ==============================================================================

def display_grades(records):
    """Chức năng 1: Xem bảng điểm và phân loại học lực."""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for i in range(len(records)):
        st = records[i]
        avg = calculate_average(st)
        
        # Phân loại học lực
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu (Cảnh báo đỏ)"
            
        print(f'{i + 1}. [{st["student_id"]}] {st["name"]:<15} | Toán: {st["math"]:<4} | Lý: {st["physics"]:<4} | Hóa: {st["chemistry"]:<4} | ĐTB: {avg:<5.2f} - {rank}')
    print("---------------------------")


def update_student_score(records):
    """Chức năng 2: Cập nhật điểm thi sinh viên (Xử lý bẫy mã SV và điểm số lỗi)."""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    id_input = input("Nhập mã sinh viên cần cập nhật: ").upper().strip()
    
    # Tìm kiếm sinh viên theo mã
    target_student = None
    for st in records:
        if st["student_id"] == id_input:
            target_student = st
            break
            
    if target_student is None:
        print(f"Không tìm thấy sinh viên mang mã {id_input} trong hệ thống!")
        return

    print(f"Tìm thấy sinh viên: '{target_student['name']}'")
    
    # Chọn môn học cần sửa
    while True:
        print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        subject_choice = input("Nhập lựa chọn của bạn: ").strip()
        if subject_choice in ['1', '2', '3']:
            break
        print("Lựa chọn môn học không hợp lệ! Vui lòng chọn từ 1 đến 3.")

    # Xác định key của môn học trong dictionary
    if subject_choice == '1':
        subject_key = "math"
        subject_name = "Toán"
    elif subject_choice == '2':
        subject_key = "physics"
        subject_name = "Lý"
    else:
        subject_key = "chemistry"
        subject_name = "Hóa"

    # Nhập và kiểm tra dữ liệu điểm mới
    while True:
        score_raw = input(f"Nhập điểm {subject_name} mới: ")
        valid_score = validate_score_input(score_raw)
        if valid_score is not None:
            break
        print("Điểm số không hợp lệ. Vui lòng nhập số từ 0 đến 10!")

    # Cập nhật điểm vào hệ thống
    target_student[subject_key] = valid_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{target_student['name']}' thành {valid_score:.1f}.")


def generate_report(records):
    """Chức năng 3: Báo cáo thống kê (Đỗ/Trượt) theo tỷ lệ phần trăm."""
    total_students = len(records)
    if total_students == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    pass_count = 0
    fail_count = 0

    for st in records:
        if calculate_average(st) >= 5.0:
            pass_count += 1
        else:
            fail_count += 1

    # Tính tỷ lệ %
    pass_percentage = (pass_count / total_students) * 100
    fail_percentage = (fail_count / total_students) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_percentage:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên (Chiếm {fail_percentage:.2f}%)")
    print("----------------------")


def find_valedictorian(records):
    """Chức năng 4: Tìm và vinh danh sinh viên Thủ khoa (ĐTB cao nhất)."""
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    # Thuật toán tìm Max
    valedictorian = records[0]
    max_avg = calculate_average(valedictorian)

    for i in range(1, len(records)):
        current_avg = calculate_average(records[i])
        if current_avg > max_avg:
            max_avg = current_avg
            valedictorian = records[i]

    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")


# ==============================================================================
# LUỒNG ĐIỀU KHIỂN CHÍNH (MAIN FLOW)
# ==============================================================================

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
=====================================================""")
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case '1':
                display_grades(student_records)
            case '2':
                update_student_score(student_records)
            case '3':
                generate_report(student_records)
            case '4':
                find_valedictorian(student_records)
            case '5':
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")

# Chạy chương trình
main()