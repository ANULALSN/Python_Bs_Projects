cart=[]
print("Welcome to Shoppifyyyy!!!!!!")
print("1.Add item\n","2.Remove Item\n","3.Update Item","\n4.View cart","\n5.Search Item\n","6.Slice cart\n","7.Sort\n","8.Exit")
while True:
   
    print("\nEnter your choice:\t")
    n=int(input())
    if n==1:
        item=input("Enter item to append:")
        cart.append(item)
    elif n==2:
        r=int(input("Enter item number to remove:"))
        cart.pop(r)
    elif n==3:
         r=int(input("Enter item number to update:"))
         up=input("Enter the new item ")
         cart[r]=up
         print(cart[r] +" updated")
    elif n==4:
        print(cart)
    elif n==5:
        #  i=int(input("Enter index to search:"))
        #  print(cart.index(i))
         sv=input("Enter search item:")
         i=0
         while(len(cart)):
            
             if(sv==cart[i]):
                 print("Value found")
                 break
             else:
                 i=i+1
         print("Item not found")
    elif n==6:
        print("\nSlicing.....")
        start=int(input("Enter start:"))
        stop=int(input("Enter stop:"))
        print(cart[start:stop])
    
    elif n==7:
         cart.sort()
         print(cart)
    else:
        print("Exiting.......")
        exit
    
