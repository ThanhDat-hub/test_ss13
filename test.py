parking_lot = []
id = 1
while True:

    choice = input('''
==================================
QUẢN LÝ BÀI XE - SMART PARKING
==================================
1. Thêm xe mới và bãi
2. Hiển thị danh sách xe trong bãi
3. Xóa xe khỏi bãi
4. Thoát chương trình
==================================
Mời bạn chọn chức năng (1-4): ''')
    if choice == "4":
        print('Thoát chương trình thành công!!!')
        break
    if choice == "1":

        while True:
            vehicle_type = input('Nhập loại xe: ').strip().title()
            if len(vehicle_type) == 0:
                print('Loại xe không được để trống, Nhập lại: ')
            else:
                break
        while True:
            car_owner = input('Nhập chủ xe: ').strip().title()
            if len(car_owner) == 0:
                print('chủ xe không được để trống, Nhập lại: ')
            else:
                break

        parking_lot.append(
            {
                'id': id,
                'type': vehicle_type,
                'owner': car_owner
            }
        )
        id += 1
    elif choice == "2":
        if len(parking_lot) == 0:
            print('Bãi xe hiện đang trống!')
        else:

            header = (f'{'ID':<2} | {'Loại xe':<10} | {'Chủ xe':<15}')
            print(header)
            print('-' * len(header))
            for value in parking_lot:
                print(f'{value['id']:<2} | {value['type']:<10} | {value['owner']:<15}')