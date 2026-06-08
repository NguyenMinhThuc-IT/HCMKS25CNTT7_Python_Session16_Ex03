def validate_gender(gender_input: str) -> bool:
    """Kiểm tra giới tính nhập vào có hợp lệ hay không (chỉ nhận Nam hoặc Nữ)."""
    cleaned_gender = gender_input.strip().lower()
    return cleaned_gender in ["nam", "nu"]

def find_patient_index(patient_list: list, patient_id: str) -> int:
    """Tìm kiếm vị trí index của bệnh nhân trong danh sách theo Mã BN.

    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    cleaned_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == cleaned_id:
            return index
    return -1

def get_non_empty_input(prompt: str, error_message: str) -> str:
    """Yêu cầu người dùng nhập chuỗi và chặn bẫy dữ liệu rỗng/khoảng trắng."""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print(error_message)
            return ""  # Trả về chuỗi rỗng để luồng chính xử lý ngắt chức năng
        return user_input

def display_patients(patient_list: list) -> None:
    """Hiển thị toàn bộ danh sách bệnh nhân đang nằm viện."""
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for idx, pt in enumerate(patient_list, start=1):
        print(f"{idx}. Mã: {pt[0]:<5} | Tên: {pt[1]:<15} | Giới tính: {pt[2]:<4} | Bệnh: {pt[3]}")

def add_patient(patient_list: list) -> None:
    """Tiếp nhận một bệnh nhân mới, chuẩn hóa dữ liệu chuỗi và lưu vào hệ thống."""
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    # 1. Nhập và kiểm tra Mã BN
    raw_id = get_non_empty_input("Nhập mã bệnh nhân: ", "Mã bệnh nhân không được để trống!")
    if not raw_id:
        return
    cleaned_id = raw_id.upper()
    
    # Bẫy 1: Kiểm tra trùng mã bệnh nhân
    if find_patient_index(patient_list, cleaned_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    # 2. Nhập và kiểm tra Tên BN
    raw_name = get_non_empty_input("Nhập tên bệnh nhân: ", "Tên bệnh nhân không được để trống!")
    if not raw_name:
        return
    # Chuẩn hóa Title Case (Ví dụ: "le van cuong" -> "Le Van Cuong")
    cleaned_name = raw_name.title()

    # 3. Nhập và kiểm tra Giới tính (Bẫy 2: Lặp bắt nhập đúng giới tính)
    while True:
        raw_gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(raw_gender):
            # Chuẩn hóa lưu trữ chữ hoa đầu: "Nam" hoặc "Nu"
            cleaned_gender = raw_gender.strip().lower().capitalize()
            break
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")

    # 4. Nhập và kiểm tra Chẩn đoán bệnh
    raw_diagnosis = get_non_empty_input("Nhập chẩn đoán bệnh: ", "Chẩn đoán bệnh không được để trống!")
    if not raw_diagnosis:
        return
    # Chuẩn hóa Capitalize (Chỉ viết hoa chữ cái đầu tiên của câu)
    cleaned_diagnosis = raw_diagnosis.capitalize()

    # Gói dữ liệu thành mảng con và thêm vào hệ thống (Thay đổi danh sách gốc qua tham chiếu)
    new_patient = [cleaned_id, cleaned_name, cleaned_gender, cleaned_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list: list) -> None:
    """Cập nhật lại chẩn đoán bệnh của bệnh nhân dựa trên Mã BN."""
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = get_non_empty_input("Nhập mã bệnh nhân cần cập nhật: ", "Mã bệnh nhân không được để trống!")
    if not raw_id:
        return

    # Tìm chỉ mục bệnh nhân
    index = find_patient_index(patient_list, raw_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.upper()}!")
        return

    # Hiển thị thông tin tìm thấy
    patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    # Nhập chẩn đoán mới
    raw_diagnosis = get_non_empty_input("Nhập chẩn đoán mới: ", "Chẩn đoán bệnh không được để trống!")
    if not raw_diagnosis:
        return
    
    # Cập nhật trực tiếp vào vị trí phần tử index 3 của list con
    patient_list[index][3] = raw_diagnosis.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list: list) -> None:
    """Tìm kiếm linh hoạt các bệnh nhân theo từ khóa tên bệnh lý và thống kê."""
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = get_non_empty_input("Nhập từ khóa tên bệnh: ", "Từ khóa tìm kiếm không được để trống!")
    if not keyword:
        return

    keyword_lower = keyword.lower()
    match_count = 0
    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        # So sánh chuỗi không phân biệt hoa thường bằng cách đưa tất cả về .lower()
        if keyword_lower in patient[3].lower():
            match_count += 1
            print(f"{match_count}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

    if match_count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    
    print(f"\nCó tổng cộng {match_count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    # Cơ sở dữ liệu mẫu ban đầu
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("=============================================")

        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            # Bẫy 4: Nhập sai lựa chọn menu (ký tự lạ, số ngoài phạm vi)
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()