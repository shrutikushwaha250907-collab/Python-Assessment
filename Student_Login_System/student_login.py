#Student Management System
student={
    "student1":{
    "name" : "a",
    "username" : "A",
    "password" : "a+",
    "Course" : "btech cse",
    "fees" : "due",
    "marks10" : "87%",
    "marks12" : "89%",
            },

    "student2":{
    "name" : "b",
    "username" : "B",
    "password" : "b+",
    "Course" : "btech cse ai/ml",
    "fees" : "no dues",
    "marks10" : "93%",
    "marks12" : "80%",
            },
    
    "student3":{
    "name" : "c",
    "username" : "C",
    "password" : "c+",
    "Course" : "btech cse ai/ml",
    "fees" : "no dues",
    "marks10" : "92%",
    "marks12" : "89%",
            },
    "student4":{
    "name" : "d",
    "username" : "D",
    "password" : "d+",
    "Course" : "bca",
    "fees" : "due",
    "marks10" : "99%",
    "marks12" : "95%",
            }
}
#authentication system
username=input("Enter your username:")
password = input("Enter your password:")
verify = None
for key, data in student.items():
    if data["username"] == username and data["password"] == password:
        verify = data
        break

if verify:
    print("Login successful")

    while True :
        print("profile:-")
        print("1 - view my profile")
        print("2 - check course ")
        print("3 - exit")
        choosen = input(" choose either 1,2 or 3 :")
        if choosen == "1":
         print(f"Name : {verify['name']}")
         print(f"Username : {verify['username']}")
         print(f"Password : {verify['password']}")
         print(f"Marks10 : {verify['marks10']}")
         print(f"Marks12 : {verify['marks12']}")
        elif choosen == "2":
         if verify["fees"] == "no dues":
            print(f"your registered course is :{verify['Course']}")
         else:
            print("Please pay your dues to view your course details.")
        elif choosen == "3":
            print("Exit! thanks for using")
            break
        else :
            print("choose 1,2,3 only")
    else:
     print("invaild id ")