import socooldata

def ToDo():
    print("1. School")
    print("2. Self")
    print("3. Chores")
    option = int(input("What is the category that you would like to start with?"))
    if option == 1:
        school()
def school():
    print(*socooldata.my_list, sep=', ')
    print(*socooldata.my_list)

ToDo()