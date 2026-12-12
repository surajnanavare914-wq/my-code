class Node:
    def __init__(self,key):
        self.key=key
        self.left=None
        self.right=None

def insert(root,key):
    if root is None:
        return Node(key)
    if key<root.key:
        root.left=insert(root.left,key)
    elif key>root.key:
        root.right=insert(root.right,key)
    else:
        print("Duplicate key,Not INserted ")
    return root    

def search(root,key):
    if root is None or root.key==key:
        return root
    if key<root.key:
        return search(root.left,key)
    else:
        return search(root.right,key)

def delete(root,key):
    if root is None:
        return None
    if key<root.key:
        root.left=delete(root.left,key)
    elif key>root.key:
        root.right=delete(root.right,key)
    else:
        if root.right is None:
            return root.left
        if root.left is None:
            return root.right
        succ=root.right
        while succ.left:
            succ=succ.left
        root.key=succ.key
        root.right=delete(root.right,succ.key)
    return root
         

def inorder(root):
    if root:
        inorder(root.left)
        print(root.key,end=" ")
        inorder(root.right)

def preorder(root):
    if root:
        print(root.key,end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.key,end=" ")

root=None
while True:
    print("1.Insertion")        
    print("2.deletion")        
    print("3.search")        
    print("4.display")        
    print("5.Exit") 

    ch=input("Enter Your Choice:")

    if ch=="1":
        key=int(input("Enter the Key:")) 
        root=insert(root,key) 
    elif ch=="2":
        key=int(input("Enter the Key:")) 
        if search(root,key):
            root=delete(root,key)
        else:
            print("Not Found ")
    elif ch=="3":
        key=int(input("Enter the Key:"))
     
        if search(root,key):
            print("Found")
        else:
            print("Not Found")

    elif ch=="4":
        if root is None:
            print("Tree is Empty")
        else:
            print("Inorder")
            inorder(root)
            print()
            print("Preorder")
            preorder(root)
            print()
            print("Postorder")
            postorder(root)
            print()
    elif ch=="5":
        break
    else:
        print("Invalid Choice.......")                   
               

                    



        
                        


