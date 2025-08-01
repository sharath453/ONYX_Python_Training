#file handling
file_name="File1.txt"
content='''Patient name: Sharath A L
Patient ID : Ps001
symptoms : Fever'''

try:
    with open(file_name,'w') as file:
        file.write(content)
        print(f"the content is sussfully written in the File : {file_name}")
except IOError as e:
    print(f"something went wrong Error: {e}")

except FileNotFoundError as a:
    print(f"the file name {file_name} not find Error: {a}")

