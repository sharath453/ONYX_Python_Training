Name=input("Enter A String")
length=len(Name)
ans=""
count=1
for i in range(length-1):
    if Name[i]==Name[i+1]:
        count=count+1
    else:
        ans=ans+str(count)+str(Name[i])
        count=1
ans=ans+str(count)+str(Name[length-1])
print(ans)
        


