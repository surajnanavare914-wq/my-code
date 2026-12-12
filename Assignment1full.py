n =int(input("Enter the customer Ids:"))

ids=[]

for i in range(n):
    x=int(input("Enter the Customer ID:"))
    ids.append(x)


key=int(input("enter the Customer ID to search:"))   

found=False 

print("Using Linear Search.........")

for i in range(n):
         if key==ids[i]:
                print("Customer ID",key,"Found At Position:",i+1)
                found=True
                break

if found==False:
       print("Customer ID",key,"NOT FOUND")   
        
print("Using Binary Search........")
ids.sort()
print("Sorted list is",ids)
found=False
low=0
high=n-1

while low<=high:
       mid=(low+high)//2
       if ids[mid]==key:
              print("Customer ID",key,"Found At position",mid+1)
              found=True
              break

       elif key>=ids[mid]:
              low=mid+1
              
       else:
              high=mid-1

if found==False:
       print("Customer ID",key,"NOT found")
                   


      