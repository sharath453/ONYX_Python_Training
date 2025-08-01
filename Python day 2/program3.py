#rotate the list by k position to the right(user will provide both the key and list)
arr=list(map(int, input("Enter the elements separated by space : ").split()))
print(arr)
key=int(input("enter the Key value to rotate : "))
print("key elements : ", key)

arr=arr[-key:] + arr[:-key]
print(arr)