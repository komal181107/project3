expensesList=[]
print("welcome to expenses tracker")

while True:
    print("========MENU========")
    print("1. add the expenses")
    print("2. view the expenses")
    print("3. view total amount of bill")
    print("4. exit")

    choice=int(input("enter your choice"))


#add the expenses


    if (choice==1):
        date=input("enter the date")
        category=input("enter category")
        discription=input("enter discription")
        amount=float(input("enter the amount"))
        
        expenses= {
             "date":date,
             "category":category,
             "discription":discription,
             "amount":amount

            }
        expensesList.append(expenses)
        print("/n congratulation your expense added is successfuly")


    #view the expenses

        if(choice==2):
            if( len(expenses)==0):
                print("no record found")
            else:
                print("these are your expenses record")
                count=1
                for allbill in expensesList:
                    print(f"number{count},allbill{["date"]},allbill{"[amount]"}")
                    count=count+1

 #view all amount

    elif(choice==3):
        total= 0
        for allbill in expensesList:
           total= total +allbill["amount"]

        print("\n total amount=",total)

    #exit
    elif(choice==4):
        print("exit")
    break
else:
    print("invalid choice please try again")