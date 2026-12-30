import json 
#create json and write data 
student={
    "name": "rahul",
     "roll_no":101,
     "marks":85
}
with open("student.json","w")as file:
    json.dump(student,file)
# read json file
with open("student.json","r")as file:
    data= json.load(file)
#display data
print("student details:")
print("name:",data["name"])
print("roll number:",data["roll_no"])
print("marks:",data["marks"])