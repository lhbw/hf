file1= open("avya.txt","r")
file2= open ("avya2.txt" ,"w") 
for line in file1.readlines() :
    if not (line.startswith ("avya")):
        print(line)
        file2.write(line)
file1.close()
file2.close()
