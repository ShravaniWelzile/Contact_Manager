import json

contacts=[]
file_path="contacts.json"

def save_contact():
   """
   saves current conatacts in list to JSON file
   """
   try:
      with open(file_path,"w") as f:
         json.dump(contacts,f,indent=4)
      print("Contacts saved successfully !!!")
   except Exception as e:
      print(f"Error saving contacts !:{e}")

def load_contacts():
   '''Loads contacts from json into global contact list'''
   global contacts
   try:
      with open(file_path,"r") as f:
         contacts=json.load(f)
      print("Contacts loaded successfully !")
   except FileNotFoundError:
      print("No existing contact file found")
      contacts=[]

def add_contact():
   new_contact={}
   while True:
      name=input("Enter contact name: ").strip()
      if name:
         new_contact['name']=name
         break
      else:
         print("Name cannot be empty . Please try again")
   new_contact['Phone No:']=input("Enter phone number: ")
   new_contact['Email']=input("Enter email address: ")

   contacts.append(new_contact)
   print(f"Contact '{new_contact['name']} added successfully !")
   save_contact()

def view_contact():

    if not contacts:
        print("No contacts found.")
        return
    
    print("\n--- Your Contacts ---")
    for i, contact in enumerate(contacts):
        print(f"Contact #{i + 1}")
        # Iterate over the key-value pairs of the dictionary.
        for key, value in contact.items():
            # Check if the value is not empty before printing.
            if value:
                print(f"  {key.capitalize()}: {value}")
        print("-" * 20)

def search_contact():
    """
    Prompts the user for a search query and finds matching contacts.
    """
    search_term = input("Enter a name or a part of a name to search for: ").lower()
    found_contacts = []
    
    for contact in contacts:
        # The 'in' operator checks if a substring exists within a string.
        if search_term in contact.get('name', '').lower():
            found_contacts.append(contact)
            
    if not found_contacts:
        print("No matching contacts found.")
    else:
        print("\n--- Search Results ---")
        for i, contact in enumerate(found_contacts):
            print(f"Result #{i + 1}")
            for key, value in contact.items():
                if value:
                    print(f"  {key.capitalize()}: {value}")
            print("-" * 20)

def main_menu():
   # load_contacts()
   while True:
      print("============= MAIN MENUE ================")
      print("1. Add Contacts")
      print("2. View all contacts")
      print("3. Search Contact")
      print("4. Exit")

      ch=int(input("Choose your choice (1-4)"))

      if(ch==1):
         add_contact()
     
      elif ch==2:
         view_contact()
      elif ch==3:
         search_contact()
      elif ch==4:
         print("Exiting Contact Manager ! Bye !")
         break
      else:
         print("Invalid choice")

main_menu()