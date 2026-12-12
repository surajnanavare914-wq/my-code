document=""
undo_stack=[]
redo_stack=[]

def make_change(new_text):
    global document
    undo_stack.append(document)
    document=new_text
    redo_stack.clear()
    print("Change made Sucessfully")

def undo_action():
    global document
    if len(undo_stack)==0:
        print("Nothing to Undo")
    else:
        redo_stack.append(document)
        document=undo_stack.pop()
        print("Undo Sucessfully")
def redo_action():
    global document
    if len(redo_stack)==0:
        print("Nothing to redo")
    else:
        undo_stack.append(document)
        document=redo_stack.pop()
        print("redo Sucessfully")
def display_document():
    print("\nCurrent Document state")
    print(document)
while True:
    print("=====Text Editor====")
    print("1.Make a change")
    print("2.undo Action")
    print("3.redo Action")
    print("4.Display Document State")
    print("5.Exit")
    choice=input("Enter your Choice:")

    if choice=="1":
        new_text=input("Enter new text:")
        make_change(new_text)
    elif choice=="2":
        undo_action()
    elif choice=="3":
        redo_action()
    elif choice=="4":
        display_document()
    elif choice=="5":
        print("Exiting the text editor")
        break
    else:
        print("Invalid Choice Please try again ")                