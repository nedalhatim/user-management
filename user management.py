import os
import time

def  clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class member:
    def __init__(self, first_name,last_name, membership_id,membership_status="inactive"):
        self.first_name = first_name
        self.last_name = last_name
        self.membership_id = membership_id
        self.membership_status = membership_status

    def display_member(self):
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Membership ID: {self.membership_id}")
        print(f"Membership Status: {self.membership_status}")
        print("-" * 20)

def create_member():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    membership_id = input("Enter membership ID: ")  
    membership_status = input("Enter membership status, or click enter : ")
    if not membership_status:
        membership_status = "inactive"

    return member(first_name, last_name, membership_id,membership_status)

#بداية فانكشن  البحث
def search_member(members):
    clear_screen()
    print("\n search by :\n")
    print("1. membership ID")
    print("2. first name")
    print("3. membership status\n")

    search_choice = input("Enter your choice: ")

    found_members = []
    if search_choice == "1":
        search_id = input("Enter membership ID to search: ")
        for x in members:
            if x.membership_id == search_id:
                found_members.append(x)
                break
    elif search_choice == "2":
        first_name = input("Enter first name to search: ")
        for x in members:
            if x.first_name.lower() ==first_name.lower():
                found_members.append(x)        
    elif search_choice == "3":
        membership_status = input("Enter the membership status to search(active / inactive): ")
        for x in members:
            if x.membership_status.lower() == membership_status.lower():
                found_members.append(x)
    if found_members:
        clear_screen()
        print("members found:")
        for x in found_members:
            x.display_member()       
    else:
        print(" members not found !")
    time.sleep(2)    
                   



#نهاية فانكشن البحث

members = []
while True:
    print("\nWelcome to Gym membership management system\n")
    print("\nChoose an action:\n")
    print("1. Add new member")
    print("2. Display all members")
    print("3. search for a member")
    print("4. Exit\n")

    choice = input("Enter your choice: ")

    if choice == "1":
        members.append(create_member())
        print("Member added successfully!")
        time.sleep(2)

    elif choice == "2":
        clear_screen()
        if members:
            print("Displaying all members.....")
            for i in members:
                i.display_member()    
            time.sleep(5)
        else:
            print("no members to display!") 
            time.sleep(2)   

    elif choice == "3":
        if members:
            search_member(members)   
        else:
            print("No members to search!")     
            time.sleep(2)     

    elif choice == "4":
        print("Exiting.....")
        break
    else:
        print("Invalid choice! Please try again.")
        time.sleep(2)
