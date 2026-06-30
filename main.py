total = 0

def menu():
    print("Welcome to CGV Cinema")
    print("Same price $10")
    print("1. Spider Man")
    print("2. Batman")
    print("3. The Avenger")
    print("4. Minions")

def snack():
    print("0. No, thanks")
    print("1. Popcorn ($4)")
    print("2. Coke Zero Sugar ($2)")
    print("3. Cheetahs ($3)")

def choose_movie():
    while True:
        menu()
        option = input("Please choose your option 1-4: ")
        if option.isdigit() and 1 <= int(option) <= 4:
            return int(option)
        print("Invalid choice. Please try again 1-4.\n")

def choose_snack():
    while True:
        snack()
        items = input("Do you want snack? ")
        if not items.isdigit():
            print("Invalid snack choice. Enter 0-3.\n")
            continue
        items = int(items)
        if 0 <= items <= 3:
            return items
        print("Invalid snack choice. Enter 0-3.\n")

option = choose_movie()
items = choose_snack()

if items == 1:
    total += 4
elif items == 2:
    total += 2
elif items == 3:
    total += 3
    
total += 10

print(f"Your total is ${total}")

