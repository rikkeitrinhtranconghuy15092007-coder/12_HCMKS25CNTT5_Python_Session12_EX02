# Hệ Thống Quản Lý Tài Khoản Tiết Kiệm TechBank - CLI
# Yêu cầu: Python script hoàn chỉnh cho quản lý sổ tiết kiệm

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


def standardize_account_id(account_id: str) -> str:
    """Chuẩn hóa mã sổ tiết kiệm: xóa khoảng trắng, viết hoa."""
    return account_id.strip().upper()


def is_valid_positive_int(value_str: str) -> bool:
    """Kiểm tra chuỗi có phải số nguyên dương không."""
    try:
        value = int(value_str)
        return value > 0
    except ValueError:
        return False


def is_valid_positive_float(value_str: str) -> bool:
    """Kiểm tra chuỗi có phải số thực dương không."""
    try:
        value = float(value_str)
        return value > 0
    except ValueError:
        return False


def find_account(account_id: str):
    """Tìm sổ tiết kiệm theo mã (đã chuẩn hóa). Trả về dict hoặc None."""
    std_id = standardize_account_id(account_id)
    for acc in saving_accounts:
        if acc["account_id"] == std_id:
            return acc
    return None


def display_menu():
    """Hiển thị menu chính."""
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")


def view_accounts():
    """Chức năng 1: Xem danh sách sổ tiết kiệm."""
    if not saving_accounts:
        print("Danh sách sổ tiết kiệm hiện đang trống")
        return

    print("Danh sách sổ tiết kiệm:")
    for idx, acc in enumerate(saving_accounts, 1):
        print(f"{idx}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
              f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
              f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")


def open_new_account():
    """Chức năng 2: Mở sổ tiết kiệm mới."""
    print("\n--- Mở sổ tiết kiệm mới ---")
    
    account_id = input("Nhập mã sổ tiết kiệm: ").strip()
    std_id = standardize_account_id(account_id)
    
    if find_account(std_id):
        print("Mã sổ tiết kiệm đã tồn tại!")
        return
    
    customer_name = input("Nhập tên khách hàng: ").strip()
    if not customer_name:
        print("Tên khách hàng không được để trống")
        return
    
    balance_str = input("Nhập số tiền gửi: ").strip()
    if not is_valid_positive_int(balance_str):
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    balance = int(balance_str)
    
    term_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()
    if not is_valid_positive_int(term_str):
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    term_months = int(term_str)
    
    rate_str = input("Nhập lãi suất năm: ").strip()
    if not is_valid_positive_float(rate_str):
        print("Lãi suất không hợp lệ!")
        return
    interest_rate = float(rate_str)
    
    # Thêm sổ mới
    new_account = {
        "account_id": std_id,
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "status": "active"
    }
    saving_accounts.append(new_account)
    print(f"Đã mở sổ tiết kiệm mới: {std_id}")


def update_account():
    """Chức năng 3: Cập nhật thông tin sổ tiết kiệm."""
    print("\n--- Cập nhật thông tin sổ tiết kiệm ---")
    
    account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip()
    std_id = standardize_account_id(account_id)
    
    acc = find_account(std_id)
    if not acc:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return
    
    if acc["status"] != "active":
        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
        return
    
    customer_name = input("Nhập tên khách hàng mới: ").strip()
    if not customer_name:
        print("Tên khách hàng không được để trống")
        return
    
    balance_str = input("Nhập số tiền gửi mới: ").strip()
    if not is_valid_positive_int(balance_str):
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    balance = int(balance_str)
    
    term_str = input("Nhập kỳ hạn mới theo tháng: ").strip()
    if not is_valid_positive_int(term_str):
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return
    term_months = int(term_str)
    
    rate_str = input("Nhập lãi suất năm mới: ").strip()
    if not is_valid_positive_float(rate_str):
        print("Lãi suất không hợp lệ!")
        return
    interest_rate = float(rate_str)
    
    # Cập nhật
    acc["customer_name"] = customer_name
    acc["balance"] = balance
    acc["term_months"] = term_months
    acc["interest_rate"] = interest_rate
    print(f"Đã cập nhật thông tin sổ tiết kiệm: {std_id}")


def close_account():
    """Chức năng 4: Tất toán sổ tiết kiệm."""
    print("\n--- Tất toán sổ tiết kiệm ---")
    
    account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip()
    std_id = standardize_account_id(account_id)
    
    acc = find_account(std_id)
    if not acc:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return
    
    if acc["status"] == "closed":
        print("Sổ tiết kiệm đã được tất toán trước đó.")
        return
    
    acc["status"] = "closed"
    print(f"Đã tất toán sổ tiết kiệm: {std_id}")


def calculate_interest_at_maturity():
    """Chức năng 5: Tính lãi dự kiến khi đến hạn."""
    print("\n--- Tính lãi dự kiến khi đến hạn ---")
    
    account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip()
    std_id = standardize_account_id(account_id)
    
    acc = find_account(std_id)
    if not acc:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return
    
    if acc["status"] != "active":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return
    
    balance = acc["balance"]
    rate = acc["interest_rate"]
    term = acc["term_months"]
    
    interest = balance * rate / 100 * term / 12
    total = balance + interest
    
    print(f"Sổ {std_id}:")
    print(f"  Tiền lãi dự kiến: {interest:,.2f} VND")
    print(f"  Tổng tiền nhận khi đến hạn: {total:,.2f} VND")


def check_early_withdrawal():
    """Chức năng 6: Kiểm tra điều kiện rút trước hạn."""
    print("\n--- Kiểm tra điều kiện rút trước hạn ---")
    
    account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip()
    std_id = standardize_account_id(account_id)
    
    acc = find_account(std_id)
    if not acc:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return
    
    if acc["status"] != "active":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return
    
    months_str = input("Nhập số tháng thực gửi: ").strip()
    if not is_valid_positive_int(months_str):
        print("Số tháng thực gửi không hợp lệ!")
        return
    actual_months = int(months_str)
    
    balance = acc["balance"]
    original_rate = acc["interest_rate"]
    term = acc["term_months"]
    
    if actual_months < term:
        # Rút trước hạn
        applied_rate = 0.5
        print("Khách hàng rút trước hạn. Áp dụng lãi suất 0.5%/năm.")
    else:
        applied_rate = original_rate
        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")
    
    interest = balance * applied_rate / 100 * actual_months / 12
    total = balance + interest
    
    print(f"Sổ {std_id}:")
    print(f"  Lãi suất áp dụng: {applied_rate}%/năm")
    print(f"  Tiền lãi thực nhận: {interest:,.2f} VND")
    print(f"  Tổng tiền thực nhận: {total:,.2f} VND")


def main():
    """Hàm chính chạy chương trình."""
    while True:
        display_menu()
        choice = input("\nNhập lựa chọn (1-7): ").strip()
        
        if choice == "1":
            view_accounts()
        elif choice == "2":
            open_new_account()
        elif choice == "3":
            update_account()
        elif choice == "4":
            close_account()
        elif choice == "5":
            calculate_interest_at_maturity()
        elif choice == "6":
            check_early_withdrawal()
        elif choice == "7":
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")


if __name__ == "__main__":
    main()