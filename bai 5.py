arr = []
n = int(input())
if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    for i in range(n):
        arr.append(input())  
    tong = 0
    co_so = False
    for x in arr:
        if x.isdigit() or (x.startswith('-') and x[1:].isdigit()):
            tong += int(x)
            co_so = True   
    if co_so:
        print(tong)
    else:
        print("Không có phần tử nào là số")