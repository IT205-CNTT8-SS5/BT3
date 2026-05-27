room = int(input("Nhập số lượng phòng:  "))
if room <= 0:
    print("Số lượng phòng không hợp lệ!!")
else:
    for i in range(1, room + 1):
        print(f"\n--- Phòng {i} ---")
        table = int(input("Nhập số lượng bàn:  "))
        chair = int(input("Nhập số lượng ghế:  "))
        if table <= 0 or chair <= 0:
            print("Dữ liệu không hợp lệ bỏ qua phòng này!!")
            continue
        elif (table > 10) or (chair > 10):
            print("Phòng quá lớn dừng nhập dữ liệu!!")
            break
        else:
            print(f"Sơ đồ chỗ ngồi phòng {i}:")
            for j in range(table):
                print("*" * chair)