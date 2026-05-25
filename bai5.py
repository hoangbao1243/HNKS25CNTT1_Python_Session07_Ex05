raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:

    print(" HE THONG GIAI MA DU LIEU KHO HANG ")
    print("1. Hien thi chuoi ma vach goc")
    print("2. Giai ma va in bao cao")
    print("3. Tra cuu theo duoi serial")
    print("4. Thoat chuong trinh")

    choice = input("Nhap lua chon cua ban (1-4): ").strip()

    if choice == "1":
        print("Du lieu goc:")
        print(raw_batch)

    elif choice == "2":

        products = raw_batch.split(";")

        valid_count = 0
        total = len(products)

        print("{:<10} {:<10} {:<10} {:<10} {:<25}".format(
            "MA SP", "XUAT XU", "NAM SX", "SERIAL", "TRANG THAI"
        ))

        for product in products:

            code = product.strip().upper()

            parts = code.split("-")

            product_type = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial.isdigit():
                status = "Pass"
                valid_count += 1
            else:
                status = "Loi Serial - Reject"

            print("{:<10} {:<10} {:<10} {:<10} {:<25}".format(
                product_type,
                country,
                year,
                serial,
                status
            ))

        print("Da giai ma thanh cong", valid_count,
              "san pham hop le / Tong so", total, "san pham")

    elif choice == "3":

        search_serial = input("Nhap 2 so cuoi serial: ").strip()

        products = raw_batch.split(";")

        found = False

        for product in products:

            code = product.strip().upper()

            parts = code.split("-")

            serial = parts[3]

            if serial[-2:] == search_serial:

                print("Tim thay san pham:")
                print(code)

                found = True

        if found == False:
            print("Khong tim thay san pham phu hop")

    elif choice == "4":
        print("Dong ca kiem kho. Chao tam biet!")
        break

    else:
        print("Chuc nang khong ton tai, vui long nhap so tu 1-4!")