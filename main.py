import sys

# 1. Contact Class: Holds the data
class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} - {self.phone}"

# 2. Node Class: For the Doubly Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

# 3. Manager Class: Handles Logic (Hash Table + Linked List)
class ContactManager:
    def __init__(self):
        self.head = None
        self.tail = None
        self.contact_map = {} # Hash Table (Dictionary)

    def add_contact(self, name, phone):
        if name in self.contact_map:
            print(f"Error: {name} already exists.")
            return

        new_contact = Contact(name, phone)
        new_node = Node(new_contact)

        # Add to Hash Table (O(1) access)
        self.contact_map[name] = new_contact

        # Add to Doubly Linked List (Append to end)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        print("Contact added successfully.")

    def search_exact(self, name):
        # Hash Table Lookup
        if name in self.contact_map:
            print(f"Found: {self.contact_map[name]}")
        else:
            print("No contact found with that exact name.")

    def search_substring(self, keyword):
        # Naive String Matching
        print(f"Searching for '{keyword}'...")
        found = False
        current = self.head
        while current:
            if keyword.lower() in current.data.name.lower():
                print(f"Match: {current.data}")
                found = True
            current = current.next
        
        if not found:
            print("No matches found.")

    def display_forward(self):
        print("\n--- All Contacts (A-Z Entry) ---")
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def display_backward(self):
        print("\n--- All Contacts (Newest First) ---")
        current = self.tail
        while current:
            print(current.data)
            current = current.prev

# 4. Main Menu Loop
def main():
    manager = ContactManager()
    
    while True:
        print("\n=== CONTACT MENU ===")
        print("1. Add Contact")
        print("2. Search by Keyword")
        print("3. Search by Exact Name")
        print("4. View Forward")
        print("5. View Backward")
        print("6. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            n = input("Name: ")
            p = input("Phone: ")
            manager.add_contact(n, p)
        elif choice == '2':
            k = input("Keyword: ")
            manager.search_substring(k)
        elif choice == '3':
            n = input("Exact Name: ")
            manager.search_exact(n)
        elif choice == '4':
            manager.display_forward()
        elif choice == '5':
            manager.display_backward()
        elif choice == '6':
            print("Exiting...")
            sys.exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()