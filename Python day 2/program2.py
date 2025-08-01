#remove dulicate from the list while keeping the first occorance
arr=list(map(int, (input("Enter the list of elements with space separated : ").split())))
for i in range(len(arr)):
    j=i+1
    while j < len(arr):
        if arr[i]==arr[j]:
            del arr[j]
        else:
            j=j+1

print("The Elements removed is : ")
for i in range(len(arr)):
    print(arr[i])