book_list= {"The Hobbit", "1984", "Dune"}
print("Library")
print("\n 1.Add book \n2.Remove book\n3.Show All\n3Search \n4.Show all\n 5.Exit")
while True:
    ch=int(input("Enter your Choice:"))
    if ch==1:
        bname=input("Enter the book name")
        book_list.add(bname)
        print(bname,"Added successfully!!!")
    elif ch==2:
        bname=input("Enter bookname to remove...")
        book_list.discard(bname)
        print("\n",bname,"Removed successfully")
    elif ch==3:
        for book in book_list:
            print(book)
    elif ch==4:
        bname=input("Enter book name to search...")
        if bname in book_list:
            print("Book found")
        else:
            print("Not found")
    else:
        print("Exit....")
        break

    
