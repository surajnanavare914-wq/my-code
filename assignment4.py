call_queue=[]

def addcall(CustomerId,CallTime):
    call=(CustomerId,CallTime)
    call_queue.append(call)
    print("Call Added successfuly..")

def Answercall():
    if len(call_queue)==0:
        print("The Queue Is empty,No calls to answer")
    else:
        call=call_queue.pop(0)
        print("Answering the Call")
        print("Custoer ID",call[0],"Call time",call[1],"Minutes")

def viewQueue():
    if len(call_queue)==0:
        print("Queue is Empty")
    else:
        print("Queue is not empty")
        for call in call_queue:
            print("Customer ID",call[0],"Call Time",call[1],"Minutes") 

def isQueueEmpty():
    if len(call_queue)==0:
        return True
    else:
        return False

#main program
while True:
    print("====Call Centre====")     
    print("1.Add call")     
    print("2.Answer Call")     
    print("3.view call Queue")     
    print("4.isQueueEmpty")     
    print("5.Exit") 
    choice=input("Enter your Choice:")

    if choice=="1":
        CustomerId=input("Enter the Customer Id:")
        CallTime=input("Enter Call time:")
        addcall(CustomerId,CallTime)
    elif choice=="2":
        Answercall()
    elif choice=="3":
        viewQueue()
    elif choice=="4":
        if isQueueEmpty() :
            print("the Que is empty")
        else:
            print("Queue is not empty")
    elif choice=="5":
        print("Exiting the Program....")    
    else:
        print("Invalid choice.Please try again")                   
        


