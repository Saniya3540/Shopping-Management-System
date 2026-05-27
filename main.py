from shopping_system import ShoppingSystem
from product import Product

ss = ShoppingSystem()
choice = 0

while choice != 6:
    print("\n--- Shopping Management System ---")
    print("1. Add Product")
    print("2. Show Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Save Data")
    print("6. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            pid = int(input("Enter product id: "))
            name = input("Enter product name: ")
            price = float(input("Enter price: "))
            qty = int(input("Enter quantity: "))
            ss.addProduct(pid, name, price, qty)

        elif choice == 2:
            ss.showProducts()

        elif choice == 3:
            pid = int(input("Enter product id: "))
            price = float(input("Enter new price: "))
            qty = int(input("Enter new quantity: "))
            ss.updateProduct(pid, price, qty)

        elif choice == 4:
            pid = int(input("Enter product id: "))
            ss.deleteProduct(pid)

        elif choice == 5:
            ss.saveData()
            print("Data saved successfully")

        elif choice == 6:
            ss.saveData()
            print("Thank you!")

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter valid input")
