parking_list = [
    {"vehicle_id": 1, "license_plate": "29A-12345", "vehicle_type": 1, "entry_hour": 8},
    {"vehicle_id": 2, "license_plate": "30B-99999", "vehicle_type": 2, "entry_hour": 9}
]

while True:
    print("""
    =======================================================
                QUẢN LÝ BÃI XE - SMART PARKING
    =======================================================
    1. Check-in (Đăng ký xe vào)
    2. Báo cáo tồn kho (Danh sách xe)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xe ra & Tính phí)
    5. Thoát chương trình
    =======================================================
    """)
    user_choice = int(input("Mời bạn nhập lựa chọn (1-5): "))

    match user_choice:
        case 1:
            new_vehicle = {}
            if len(parking_list) == 0:
                new_vehicle["vehicle_id"] = 1
            else:
                new_vehicle["vehicle_id"] = parking_list[-1]["vehicle_id"] + 1

            while True:
                license_plate_input = input("Nhập biển số xe: ")
                if license_plate_input == "":
                    print("Biển số không được để trống!")
                else:
                    flag = False
                    for vehicle in parking_list:
                        if vehicle["license_plate"] == license_plate_input:
                            print("Biển số đã tồn tại trong hệ thống! Vui lòng nhập lại.")
                            flag = True
                            break
                    if flag == False:
                        new_vehicle["license_plate"] = license_plate_input
                        break
            while True:
                vehicle_type_input = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                if vehicle_type_input == 1 or vehicle_type_input == 2:
                    new_vehicle["vehicle_type"] = vehicle_type_input
                    break
                else:
                    print("Loại xe phải là 1 hoặc 2!")
            while True:
                entry_hour_input = int(input("Nhập giờ vào: "))
                if entry_hour_input >= 0:
                    new_vehicle["entry_hour"] = entry_hour_input
                    break
                else:
                    print("Giờ vào không hợp lệ!")
                    
            parking_list.append(new_vehicle)
            print(f"Thêm xe thành công! ID {new_vehicle['vehicle_id']}")
        case 2:
            if not parking_list:
                print("Thông báo: Bãi xe hiện đang trống!")
            else:
                print(f"{'ID':<20} | {'Biển số':<20} | {'Loại xe':<20} | {'Giờ vào':<20}")
                for vehicle in parking_list:
                    if vehicle["vehicle_type"] == 1:
                        vehicle_type_name = "Xe máy"
                    else:
                        vehicle_type_name = "Ô tô"
                    print(f"{vehicle['vehicle_id']:<20} | {vehicle['license_plate']:<20} | {vehicle_type_name:<20} | {vehicle['entry_hour']:<20}")
        case 3:
            license_plate_search = input("Nhập biển số xe cần tìm: ")
            flag = False
            for vehicle in parking_list:
                if vehicle["license_plate"] == license_plate_search:
                    print("Thông tin chi tiết:", vehicle)
                    flag = True
                    break
            if flag == False:
                print(f"Lỗi: Không tìm thấy biển số {license_plate_search} trong hệ thống!")
        case 4:
            license_plate_exit = input("Nhập biển số xe cần ra: ")
            found = False
            for index, vehicle in enumerate(parking_list):
                if vehicle["license_plate"] == license_plate_exit:
                    found = True
                    exit_hour_input = int(input("Nhập giờ ra: "))
                    if exit_hour_input >= vehicle["entry_hour"]:
                        parking_duration = exit_hour_input - vehicle["entry_hour"]
                        if vehicle["vehicle_type"] == 1:
                            parking_fee = parking_duration * 5000
                        else:
                            parking_fee = parking_duration * 10000
                        print(f"Tổng phí phải trả: {parking_fee} VNĐ")
                        parking_list.pop(index)
                        print(f"Đã xóa xe ID {vehicle['vehicle_id']} thành công!")
                    else:
                        print("Lỗi: Giờ ra phải >= Giờ vào!")
                    break
            if found == False:
                print(f"Lỗi: Không tìm thấy biển số {license_plate_exit} trong hệ thống!")
        case 5:
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-5!")
