print("Welcome to Namara Goat Farm")
print("---------------------------")

goats = []

while True:
    print("\n1. Add a goat")
    print("2. Show all goats")
    print("3. Count goats")
    print("4. Exit")
    
    choice = input("Choose 1, 2, 3 or 4: ")
    
    if choice == "1":
        name = input("Goat name: ")
        age = input("Age in months: ")
        price = input("Price in UGX: ")
        goats.append([name, age, price])
        print(name + " added successfully!")
        
    elif choice == "2":
        print("\nMy Goats:")
        for goat in goats:
            print("- " + goat[0] + ", " + goat[1] + " months, UGX " + goat[2])
            
    elif choice == "3":
        print("Total goats: " + str(len(goats)))
        
    elif choice == "4":
        print("Goodbye from Namara Goat Farm!")
        break