arr=[]
n = int(input())
if n == 0:
    print("Mảng không có phần tử")
    quit()
for i in range(n):
    arr.append(str(input()))
for j in range(len(arr)):
    if arr[j].isdigit():
        print(arr[j], end=' ')
