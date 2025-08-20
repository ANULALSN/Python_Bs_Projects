student_db={}
print("Student database....\n")
print("1.Add Student\n2.Remove Student\n3.Update Student\n4.Display\n5.search\n6.Exit")

while True:
    print("Enter Choice:")
    ch=int(input())
    if ch==1:
        rollno=int(input("Enter rollno"))
        name=input("Student name = ")
        student_db[rollno]=name
    elif ch==2:
        rnd=int(input("Enter rollno to delete"))
        print("Removed "+ student_db.pop(rnd))
    elif ch==3:
        rnd=int(input("Enter rollno to update"))
        new_name=input("Enter New Student name = ")
        student_db[rollno]=new_name
    elif ch==4:
        for rollno,name in student_db.items():
            print(f"{rollno}\t\t{name}")
    elif ch==5:
        rollno=int(input("Rollno to search:"))
        if rollno in student_db:
            print("Found " +student_db[rollno])
        else:
            print("Not found")
    
    else:
        # 7. Exit
        print("Exiting the program. Goodbye!")
        break    


    
