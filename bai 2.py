arr = [int (i) for i in input().split()]
if not arr:
    print("Không có số lớn nhất")
else:
    print("số lớn nhất : ",max(arr))
    print("vị trí: ",arr.index(max_value))
