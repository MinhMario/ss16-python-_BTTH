blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7}| {'Người Hiến':<17}| {'Nhóm Máu':<9}| {'Thể Tích':<9}| Ngày Hết Hạn")
    print("-" * 62)

    total = 0
    for bag in inventory:
        parts = bag.split("-")
        ma, ten, nhom, the_tich, ngay = parts[0], parts[1], parts[2], parts[3], parts[4]
        total += int(the_tich)
        print(f"{ma:<7}| {ten:<17}| {nhom:<9}| {the_tich:<6} ml | {ngay}")

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total} ml.")


def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")

    ma = input("Nhập mã túi máu mới: ").strip().upper()
    if ma == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if bag.startswith(ma + "-"):
            print(f"Lỗi: Mã túi máu {ma} đã tồn tại! Vui lòng nhập mã khác.")
            return

    ten = input("Nhập tên người hiến: ").strip().title()
    if ten == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    nhom = input("Nhập nhóm máu: ").strip().upper()

    while True:
        the_tich = input("Nhập thể tích (ml): ").strip()
        if the_tich.isdigit() and int(the_tich) > 0:
            break
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")

    ngay = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    record = "-".join([ma, ten, nhom, the_tich, ngay])
    inventory.append(record)

    print(f"\nThành công: Đã nhập túi máu {ma} vào kho!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(record)


def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    ma = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if ma == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        parts = bag.split("-")
        if parts[0] == ma:
            ngay_moi = input("Nhập ngày hết hạn mới: ").strip()
            parts[4] = ngay_moi
            inventory[i] = "-".join(parts)
            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {ma}!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {ma} trong kho!")


def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")

    ma = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if ma == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i, bag in enumerate(inventory):
        if bag.split("-")[0] == ma:
            inventory.pop(i)
            print(f"\nThành công: Đã xuất túi máu {ma} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {ma} trong kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ").strip()
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        match int(choice):
            case 1: display_inventory(blood_inventory)
            case 2: add_blood_bag(blood_inventory)
            case 3: update_expiry(blood_inventory)
            case 4: remove_blood_bag(blood_inventory)
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()