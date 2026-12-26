# BANK MANAGEMENT SYSTEM IN PYTHON

balance = 1000

while True:
    print("\n==== BANK MANAGEMENT SYSTEM=====")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")
    
    choice= int(input("\nEnter your choice:"))
    
    if choice==1:
        print("Your Balance is: Rs.", balance)
        
    elif choice==2:
        amount= float(input("Enter deposit amount:"))
        
        if amount> 0:
         balance = balance + amount
         print("Money Deposited Successfully")
        else:
            print("invalid amount!")
    elif choice ==3:
        amount= float(input("enter deposit amount"))
        
        if amount > 0 and amount<= balance:
         balance= balance -amount
         print("Money withdrawn Successfully!")
        else:
            print("insufficient Balance or Invalid Amount")
    elif choice==4:
        print("Thank you for using our bank")
        break
    
    else:
        print("Invalid Choice")
        
    
        
        
        
        
     
        
        


        
    
        
    

        
        
        
        
        
        
    
        
        
        


        
    
          
    