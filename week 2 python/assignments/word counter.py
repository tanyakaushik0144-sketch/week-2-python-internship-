with open("count.txt","w")as file:
 file.write("python is easy.\n")
 file.write("i am learning python.\n")
 file.write("python is interesting.")
with open("count.txt","r")as file:
    data = file.read()

words= data.split()
lines= data.splitlines()
characters=len(data)

print("total words:",len(words))
print("total lines:",len(lines))
print("total characters:",characters)