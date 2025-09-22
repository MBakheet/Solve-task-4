stidents = []
def add_std(name):
    stidents.append(name)
    print("Add is Successfully")
def remove_std(name):
    if name in stidents:
        stidents.remove(name)
        print("Delete is Successfully")
    else:
        print("Student not found")
def sort_std():
    stidents.sort()
    print("Sort is Successfully")
def serch_in_list(lst, item): 
    if item in lst:
        return lst.index(item)    
    else:
        return "not found"
def print_std():
    print(stidents)
while True:
    print("\nWhat Do you want do ?")
    print(" 1 : Add Student ")
    print(" 2 : Remove Student ")
    print(" 3 : Sort the Student ")
    print(" 4 : Search for the Student ")
    print(" 5 : print Student ")
    print(" 6 : Exit ")
    opre = int(input("What is your choice: "))
    if opre == 1:
        name = input("Enter the name of Student: ")
        add_std(name)
    elif opre == 2:
        name = input("Enter the name of Student: ")
        remove_std(name)
    elif opre == 3:
        sort_std()
    elif opre == 4:
        name = input("Enter the name of Student: ")
        result = serch_in_list(stidents, name)
        print("Search result:", result)
    elif opre == 5 :
        print_std()
    else:
        print("Thank You")
        break