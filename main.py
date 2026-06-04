cars = []
next_id = 1

while True:
    print("===========================================")
    print("     QUẢN LÍ BÃI XE - SMART PARKING")
    print("===========================================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Xóa xe khỏi bãi (khi xe ra)")
    print("4. Thoát chương trình")
    print("===========================================")

    choice = input("Nhập vào lựa chọn của bạn (1 - 4): ")

    if choice == "4":
        print("Thoát chương trình")
        break

    elif choice == "1":
        while True:
            car_type = input("Nhập loại xe: ").strip()
            if car_type:
                break
            print("Loại xe không được để trống!")

        while True:
            owner = input("Nhập tên chủ xe: ").strip()
            if owner:
                break
            print("Tên chủ xe không được để trống!")

        car = {
            "id": next_id,
            "type": car_type,
            "owner": owner
        }

        cars.append(car)

        print(f"Đã thêm xe thành công!")
        next_id += 1

    elif choice == "2":
        if not cars:
            print("Bãi xe hiện đang trống!")
        else:
            header = f"{'ID':<5}|{'Loại xe':<20}|{'Chủ xe':<30}"
            print(header)
            print("-" * len(header))

            for car in cars:
                print(
                    f"{car['id']:<5}|"
                    f"{car['type']:<20}|"
                    f"{car['owner']:<30}"
                )

    elif choice == "3":
        if not cars:
            print("Bãi xe hiện đang trống!")
        else:
            delete_id = int(input("Nhập ID cần xóa: "))

            for car in cars:
                if car["id"] == delete_id:
                    cars.remove(car)
                    print(f"Đã xóa xe thành công!")
                    break
                else:
                    print("Không tìm thấy xe để xóa!")
    else:
        print("Lựa chọn không hợp lệ!")