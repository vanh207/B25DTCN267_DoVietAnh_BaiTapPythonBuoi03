n = int(input("Nhập số phần tử n: "))

if n < 3:
    print("Cần nhập tối thiểu 3 phần tử để kiểm tra quy luật Fibonacci!")
else:
    arr = []
    for i in range(n):
        arr.append(int(input(f"Nhập phần tử thứ {i}: ")))
    la_fibonacci = True
    for i in range(2, n):
        if arr[i] != arr[i-1] + arr[i-2]:
            la_fibonacci = False  
            break
    if la_fibonacci:
        print("Mảng vừa nhập là dãy số Fibonacci.")
    else:
        print("Mảng vừa nhập KHÔNG phải là dãy số Fibonacci.")