arr=[]
n = int(input())
if n == 0:
    print("Mảng không có phần tử")
    quit()
if n<0: 
    print("Số lượng phần tử không hợp lệ")
    quit()
count = 0
for i in range(5):
    arr.append(int(input()))
    count+=arr.count((arr[i]<0))
print(count)