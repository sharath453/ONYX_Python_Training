#finding all the unique triplate summing to zero (user input list 0f zero)
arr=list(map(int, input("Enter the numbers Serapated by space : ").split()))
itssum=False
for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i]+arr[j]+arr[j+1]==0:
            itssum=True
            break

if(itssum):
    print(f"the Elements which can lead to zero is", {arr[i]:arr[j+1]})
else:
    print("no one present in this")