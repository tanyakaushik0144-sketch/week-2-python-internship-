contacts={}
while True:
    print("\n1. add") 
    print("2.search")
    print("3.update")
    print("4.delete")
    print("5.exit")

    choice = input("enter choice:")
    if choice =="1":
        name = input("enter name:")
        phone = input("enter phone:")
        contacts[name]= phone
        print("contact added")                           
    elif choice == "2":
        name = input("enter name:")
        if name in contacts:
            print("phone:",contacts[name]) 
        else:
            print("contact not found ")
    elif choice == "3":
        name= input("enter name:")
        if name in contacts:
            contacts[name]= input("new phone:")
            print("contact updated")
        else:
            print("contact not found")
    elif choice =="4":
        name = input("enter name:")
        if name in contacts:
            del contacts[name]
            print("contact deleted")
        else:
            print("contact not found")
    elif choice == "5":
        print("all contacts:",contacts)
        break
    else:
        print("invalid choice")
    
    

