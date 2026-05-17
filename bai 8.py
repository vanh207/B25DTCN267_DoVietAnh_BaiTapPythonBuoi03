arr = []
while True:
    print("\n================== MENU ===================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")
    
    luachon = input("Lựa chọn của bạn: ")
    print()
    
    match luachon:
        case "1":
            n = int(input("Nhập số lượng phần tử n: "))
            arr = [] 
            for i in range(n):
                arr.append(int(input(f"Nhập phần tử thứ {i}: ")))
            print("-> Đã nhập mảng thành công!")
        case "2":
            if not arr:
                print("-> Mảng đang trống!")
            else:
                print("Các phần tử đang quản lý:", arr)
        case "3":
            if not arr:
                print("-> Mảng trống!")
            else:
                mang_chan = [x for x in arr if x % 2 == 0]
                print("Các phần tử chẵn:", mang_chan)
                print("Tổng các phần tử chẵn:", sum(mang_chan))
        case "4":
            if not arr:
                print("-> Mảng trống!")
            else:
                print("Giá trị lớn nhất (Max):", max(arr))
                print("Giá trị nhỏ nhất (Min):", min(arr))
        case "5":
            if not arr:
                print("-> Mảng trống!")
            else:
                mang_snt = []
                for x in arr:
                    if x >= 2:
                        la_snt = True
                        for i in range(2, int(x**0.5) + 1):
                            if x % i == 0:
                                la_snt = False
                                break
                        if la_snt:
                            mang_snt.append(x)
                            
                print("Các số nguyên tố trong mảng:", mang_snt)
                print("Tổng các số nguyên tố:", sum(mang_snt))
        case "6":
            if not arr:
                print("-> Mảng trống!")
            else:
                so_can_tim = int(input("Nhập vào số cần thống kê: "))
                print(f"Số {so_can_tim} xuất hiện {arr.count(so_can_tim)} lần.")
        case "7":
            if not arr:
                print("-> Mảng trống!")
            else:
                val = int(input("Nhập giá trị phần tử cần thêm: "))
                idx = int(input(f"Nhập vị trí chỉ định (0 đến {len(arr)}): "))
                if 0 <= idx <= len(arr):
                    arr.insert(idx, val)
                    print("-> Thêm thành công! Mảng hiện tại:", arr)
                else:
                    print("-> Vị trí không hợp lệ!")
        case "8":
            print("-> Tạm biệt! Chương trình đã kết thúc.")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 8.")