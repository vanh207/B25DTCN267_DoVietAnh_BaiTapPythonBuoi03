import time
arr = []
n = int(input())
if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    for i in range(n):
        arr.append(int(input()))
    mang_loc = []
    for x in arr:
        if x not in mang_loc:
            mang_loc.append(x)
    if len(mang_loc) < 2:
        print("Không có số lớn thứ hai")
    else:
        mang_loc.sort()          
        print(mang_loc[-2])