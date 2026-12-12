n = int(input("Enter the number of Employee:"))
salaries=[]

for i in range(n):
    salary=float(input("Enter the the Salay of Employe:"))
    salaries.append(salary)

#selction Sort
sel=salaries[:]
for i in range(n-1):
    min_index=i
    for j in range(i+1,n):
        if sel[j]<sel[min_index]:
            min_index=j
    sel[i],sel[min_index]=sel[min_index],sel[i]  

print("\nselection Sort")
print("salaries in accending order")
for salary in sel:
    print(salary)

print("\nPrint Top 5 salaries Of Employee")
count=min(5,n)
for i in range(1,count+1):
    print(sel[-i])

#bubble sort

bub=salaries[:]
for i in range(n-1):
    for j in range(n-i-1):
        if bub[j]>bub[j+1]:
            bub[j],bub[j+1]=bub[j+1],bub[j]

print("\n Bubble Sort")
print("Salaries in accending order:")
for salary in bub:
    print(salary)

print("Print top 5 salaries:")
count=min(5,n)
for i in range(1,count+1):
    print(bub[-i])




