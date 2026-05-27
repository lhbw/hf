outputfile= open("sourse.txt","w")
                  
inputfile =open("avya2.txt","r")

line_seen=set()
for line in inputfile :
    if line not in line_seen:
        outputfile.write(line)
        line_seen.add(line)
inputfile.close() 
outputfile.close()       
                 
