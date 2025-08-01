#Sort a tuple of mixed types while preservaing types
arr=input("Enter the elements : ")
int_one=[]
String_list=[]
for i in range(0, len(arr)):
    if type(arr[i])==int:
        int_one.append(arr[i])
    else:
        String_list.append(arr[i])

final_list=int_one+String_list
print(final_list)