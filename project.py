# Add room
def add_room(roomsID, isAvailable):
    while True:
        try:
            rooms_to_add = int(input("How many rooms you want to add : "))
        except ValueError:
                print("Invalid Datatype. Enter integers only.\n")
                continue
        if rooms_to_add <= 0:
            print("Cannot be negative or zero")
            continue
        for i in range(rooms_to_add):
            roomsID.append("R-" + str(len(roomsID)+1))  
            isAvailable.append(True)                   
        print("Room added Succesfully")
        break
    
    


#Remove room
def remove_room(roomsID,isAvailable):
    while True:
        if len(roomsID) > 0:
            try:
                rooms_to_remove = int(input("Enter number of rooms to remove : "))
            except ValueError:
                print("Invalid Datatype. Enter integers only.\n")
                continue
            if rooms_to_remove > 0:
                for i in range(rooms_to_remove):
                    del roomsID[len(roomsID) - 1]
                    del isAvailable[len(isAvailable) - 1]
                print("Rooms removed successfully")
                break
            else:
                print("Please Enter a positive value")
                continue
        else:
            print("There are no rooms to remove")


#Display number of rooms
def display_rooms(roomsID, isAvailable):
    if len(roomsID) != 0:    
        print("Rooms details : ")
        for i in range(len(roomsID)):
            print(roomsID[i], "  ", "Available" if isAvailable[i] else "Booked")
    else:
        print("There are no rooms.")


#Add employee
def addEmployee(employee_names, employee_salary):
        nameEmp = input("Enter the Name of the Employee: ").title()
        if not nameEmp.strip():
            return
        while True:
            try:
                salary = int(input("Enter Employee Salary : "))
                break
            except ValueError:
                print("Enter integers only.")

        if salary == 0:
            return
        
        employee_names.append(nameEmp)
        employee_salary.append(salary)

        print("Employee \"",nameEmp,"\" Added!")
        
        


#Remove employee
def remove_Employee(employee_names, employee_salary):
    found = False
    if len(employee_names) > 0:
        
        name = input("Enter the Name of the Employee: ").title()

        if not name.strip():  # check for empty string
            return
        for i in range(len(employee_names)):
            if employee_names[i] == name:   
                employee_names.pop(i)
                employee_salary.pop(i)

                print("Employee \"",name,"\" removed!")
                found = True
                break

        if not found:
            print("Employee not found!")
    else:
        print("There are no Employees to remove!")       



#Display Employee info
def display_employee_info(employee_names, employee_salary):
    print(f"{'Employee Name':<18} : {'Salary':>9}")
    if len(employee_names) > 0:
        for i in range(len(employee_names)):
            print(f"{employee_names[i]:<18} : {employee_salary[i]:>9}")
    else:
        print("There are no Employees!")


def search_by_employee(employee_names,employee_salary):
    name = input("Enter the name of the Employee : ").title()
    
    for employee in employee_names:
        if name in employee:
            idx = employee.index(employee)
            print("Name : ",employee)
            print(f"Salary : {employee_salary[idx]}")
            return
    print("Employee not found")


# Manager Function
def manager_module():
    try: 
        employee_names = []
        employee_salary = []
        #importing employee data
        with open("Employee_data.txt","r") as f:
            for line in f:
                name,salary = line.strip().split(",")
                employee_names.append(name)
                employee_salary.append(int(salary))
    except FileNotFoundError:
        print("Room file not found, Starting with empty Employee data")


    while True:
        print("\n0 Exit the Portal.\n1 Add Room\n2 Remove Room\n3 Display rooms Info\n4 Add Employee\n5 Remove Employee\n6 Display Employee Info\n7 Search by Employee Name ")
        try:
            choice = int(input("\nEnter Your Choice : "))
        except ValueError:
            print("Invalid Datatype. Enter integers only.")
            continue
        if choice == 0:
            print("\nExiting the Manager Module...")
            
            #saving the employee data in file
            with open("Employee_data.txt","w") as f:
                for i in range(len(employee_names)):
                    name = employee_names[i]
                    salary = employee_salary[i]
                    f.write(f"{name},{salary}\n")        
            break
        elif choice == 1:
            add_room(roomsID,isAvailable)
            
        elif choice == 2:
            remove_room(roomsID,isAvailable)
             
        elif choice == 3:
            display_rooms(roomsID, isAvailable)
            
        elif choice == 4:
            addEmployee(employee_names, employee_salary)
            
        elif choice == 5:
            remove_Employee(employee_names, employee_salary)
        elif choice == 6:
            display_employee_info(employee_names, employee_salary)
        elif choice == 7:
            search_by_employee(employee_names,employee_salary)   
        
        else:
            print("Invalid Entry")
            

             

#Display Available Rooms
def display_available_rooms(roomsID, isAvailable):
    if any(isAvailable): # check if there is any true value
        print("Available Rooms : ")
        for i in range(len(roomsID)):
            if isAvailable[i]:
                print(roomsID[i])

    else:
        print("No Room Available for booking")



#Add Guest
def add_Guest(guest_name,guest_room,roomsID,isAvailable):
    if any(isAvailable):
        name = input("Enter the Guest name : ").title()
        if not name.strip(): # checks if name is empty
            return
        for i in range(len(isAvailable)):
            if isAvailable[i]:
                guest_name.append(name)
                isAvailable[i] = False
                guest_room.append(roomsID[i])

                print(f"Guest \" {name} \" added in Room : {roomsID[i]}")
                break
    else:
        print("No rooms Available to add Guest")


#Display guest info
def display_guests(guest_name, guest_room):
    print("\nGuest List:")
    print(f"{"Guest Name":<18s} : {"Room ID":>9s}")
    for i in range(len(guest_name)):
        print(f"{guest_name[i]:<18s} : {guest_room[i]:>9s}")


#Check Out
def check_out(guest_name,guest_room,roomsID,isAvailable):
    if len(guest_name) != 0:
        name = input("Enter the Guest name : ").title()
        if not name.strip():
            return
        guest_found = False
        room = ""
        for i in range(len(guest_name)):
            if name == guest_name[i]:
                guest_name.remove(name)
                room = guest_room.pop(i)
                guest_found = True
                print(f"The Guest {name} has been Checked Out!")
                break
        if guest_found:
            index = roomsID.index(room)
            isAvailable[index] = True       # To update the room Availability
        else:
            print("No guest found with this name")
    else:
        print("There are no guests for Check-Out")    
#Search by Room id
def search_by_roomid(roomsID,isAvailable,guest_name,guest_room):
    room_id = input("Enter the room ID : ").title()
    index = roomsID.index(room_id)
    if isAvailable[index]:
        print("Status : Available")
    else:
        print("Status : Booked")
        if room_id in guest_room:
            guestidx = guest_room.index(room_id)
            print(f"Guest Name : {guest_name[guestidx]}")


def search_guest(guest_name,guest_room):
    name = input("Enter the name of the guest : ").title()
    
    for guest in guest_name:
        if name in guest:
            idx = guest_name.index(guest)
            print("Guest Name : ",guest)
            print(f"Room : {guest_room[idx]}")
            return
    print("Guest not found")



    


#receptionist function
def receptionist_module():
    try:
        guest_name = []
        guest_room = []
        # Retrieve guest data from file
        with open("guest_data.txt","r") as file:
            for line in file:
                name, room =  line.strip().split(",")
                guest_name.append(name)
                guest_room.append(room)
    except FileNotFoundError:
        print("Guest file not found. starting with empty Guest data")
    
    while True:
        print("\n0 Exit the Portal\n1 Check Available Rooms\n2 Add Guest/Check-in\n3 Checkouts\n4 Display Room Info\n5 Display Guest info\n6 Search by Room ID\n7 Search by Guest name ")
        try:
            choice = int(input("\nEnter Your Choice : "))
        except ValueError:
            print("Invalid Datatype. Enter integers only.")
            continue
        if choice == 0:
            print("\nExiting the receptionist module...")

            # Store guest data into file
            with open("guest_data.txt","w") as file:
                for i in range(len(guest_name)):
                    name = guest_name[i]
                    room = guest_room[i]
                    file.write(f"{name},{room}\n")
            break
        elif choice == 1:
            display_available_rooms(roomsID, isAvailable)
            
        elif choice == 2:
            add_Guest(guest_name,guest_room,roomsID,isAvailable)
            
        elif choice == 3:
            check_out(guest_name,guest_room,roomsID,isAvailable)

        elif choice == 4:
            display_rooms(roomsID, isAvailable) 

        elif choice == 5:
            display_guests(guest_name,guest_room) 

        elif choice == 6:
            search_by_roomid(roomsID,isAvailable,guest_name, guest_room)

        elif choice == 7:
            search_guest(guest_name,guest_room)
        else:
            print("Invalid Entry")
            
        





#Main
def main():
    print("\n=== Hotel Management System ===")
    try:
        

        # Reading line by line from file. Each line contains "Name,Salary" or "RoomID,Status".
        # Using strip() to remove newline, and split(",") to separate values.

        with open("room_data.txt", "r") as file:
            for line in file:
                roomId, available = line.strip().split(",")
                roomsID.append(roomId)
                isAvailable.append(available == "True") # we do this to convert it into boolean else it is stored as String
    # Handles exception when file is not found
    except FileNotFoundError:
        print("Room file not found, starting with empty room data")

    while True:
        # Handles exception when input is not integer
        try:
            status = int(input("\n0 Exit the Portal\n1 Login as Manager\n2 Login as Receptionist\n\nEnter your Login Status : "))
        except ValueError:
                print("Invalid Datatype. Enter integers only.")
                continue
        
        if status == 0:
            print("\nThanks for using the Hotel Management System\n")

            # Saving room data into a file for later use
            with open("room_data.txt", "w") as file:
                for i in range(len(roomsID)):
                    roomId = roomsID[i]
                    available = isAvailable[i]
                    file.write(f"{roomId},{available}\n")
            break
        elif status == 1:
            manager_module()  # calling the manager module
            
        elif status == 2:
            receptionist_module()  # calling the receotionist module
            
        else:
            print("Invalid Entry.")
            
roomsID = []
isAvailable = []
main()
