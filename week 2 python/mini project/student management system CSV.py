import csv 
with open("student.csv","w",newline="")as file:
    writer= csv.writer(file)
    writer.writerow(["roll number","name","marks"])
print("file created successfully")
while True:
    print("1. add student")
    print("2. search student")
    print("3.delete student")
    print("4.view all student")
    print("5.exit")
    choice= input("enter your choice:")
    # student add
    if choice =="1":
        roll=input("enter roll number:")
        name=input("enter name:")
        marks=input("enter marks:")
        with open("student.csv","a",newline="")as file:
            writer=csv.writer(file)
            writer.writerow([roll,name,marks])
        print("student added successfully!")
    #search student
    elif choice =="2":
        roll=input("enter roll number to search:")
        with open ("student.csv","r")as file:
            reader= csv.reader(file)
            for row in reader:# checks  each student row
                if row[0]== roll:
                    print("name:",row[1])
                    print('marks:',row[2])
    # deleted 
    elif choice =="3":
        roll=input("enter roll no:")
        students=[]
        with open("student.csv","r")as file:
            for row in csv.reader(file):
                if row[0]!=roll:
                    students.append(row)
        with open("student.csv","w",newline="")as file:
            writer=csv.writer(file)
            writer.writerows(students)
            print("deleted!")
    #display all
    elif choice=="4":
        with open("student.csv","r")as file:
            reader=csv.reader(file)
            for row in reader:
                print(row)
    elif choice =="5":
        print("thankyou!")
        break 
