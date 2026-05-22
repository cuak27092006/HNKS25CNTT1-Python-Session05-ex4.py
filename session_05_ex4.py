so_phong = int(input("Nhập số lượng phòng học: "))

if so_phong <= 0:
    print("Số lượng phòng học không hợp lệ")

else:

    for phong in range(1, so_phong + 1):

        print("Phòng học số:", phong)

        so_hang = int(input("Nhập số hàng ghế: "))
        so_ghe = int(input("Nhập số ghế mỗi hàng: "))

        if so_hang <= 0 or so_ghe <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if so_hang > 10 or so_ghe > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        for hang in range(so_hang):

            dong = ""

            for ghe in range(so_ghe):
                dong += "*"

            print(dong)