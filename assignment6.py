size=10
hash_table=[None]*size

def hash_function(key):
    return key % size

def insertion(key):
    index=hash_function(key)
    free=None
    for i in range(size):
        new_index= (index+i) % size
        slot=hash_table[new_index]
        if slot==key:
            print("Key is Already existing")
        if free is None and (slot is None or slot=="Deleted"):
            free=new_index
        if slot is None:
            break
    if free is None:
        print("Hash table is Fool,can not inserted new key")

    else:
        hash_table[free]=key
        print("Insertion Successfully")

def search(key):
    index=hash_function(key)
    for i in range(size):
        new_index=(index+i)%size
        if hash_table[new_index] is None:
            break
        if hash_table[new_index]==key:
            print("key",key,"found at index",new_index)
            return
    print("key",key,"Not Found")


def deletion(key):
    index=hash_function(key)
    for i in range(size):
        new_index=(index+i) % size
        if hash_table[new_index] is None:
            break
        if hash_table[new_index]==key:
            hash_table[new_index]="Deleted"
            print("key Deleted Successfully")
            return
    print("key",key,"Not Found")


def display():
    for i in range(size):
        print("index",i,":",hash_table[i])


while True:
    print("1.Insert a Key")        
    print("2.Search a Key")        
    print("3.Delete a Key")        
    print("4.Display the Table")        
    print("5.exit")

    ch=input("Enter your Choice:")

    if ch=="1" :
        key=int(input("Enter  Key  To insert:"))
        insertion(key)  

    elif ch =="2":
        key=int(input("Enter key to search:"))
        search(key)
    elif ch =="3":
        key=int(input("Enter  key to delete:"))
        deletion(key)
    elif ch =="4":
        print("Displaying all key Of Hash Table:")
        display()
    elif ch=="5":
        print("Program terminated")
        break
    else:
        print("Invalid Choice, please try again")                    


