#STUDENT MARKS MANAGEMENT SYSTEM
while True:
    print("\n=====STUDENT MARKS MANAGEMENT====")
    print("1. Enter Student Marks")
    print("2.Display Result")
    print("3.Exit")
    
    choice=int(input("\nEnter your choice:"))
    
    if choice==1:
        print("\nEnter marks of 6 subjects:")
        
        m1=int(input("Subject 1: "))
        m2=int(input("Subject 2:"))
        m3=int(input("Subject 3:"))
        m4=int(input("Subject 4:"))
        m5=int(input("Subject 5:"))
        m6=int(input("Subject 6:"))
        
        print("\nMarks Saved Successfully!")
        
    elif choice==2:
        total= m1 + m2 + m3 + m4 + m5 + m6
        percentage= total / 6
        
        print("\nTotal Marks:", total)
        print("Percentage:", percentage,"%")
        
        if(m1 >=35 and m2>=35 and m3>=35 
           and m4>=35 and m5>=35 and m6>=35):   
            
            print("Result:PASS")
            
            if percentage>=75:
                print("Grade:A")
            elif percentage >=60:
                print("Grade:B")
            elif percentage>=45:
                print("Grade C")
            else:
                print("Grade:D")
                
        else:
            print("Result:FAIL")
            
    elif choice==3:
        print("\nThank you!")
        break
    
    else:
        print("\nInvalid Choice!") 