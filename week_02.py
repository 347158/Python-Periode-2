print("Hello Periode 2!")

def choose_difficulty():
    print("\nChoose your difficulty:")
    print("1. Easy - 150 gold")
    print("2. Normal - 100 gold")
    print("3. Hard - 50 gold")

    choice = input("Choose difficulty: ")

    if choice == "1":
        return 150
    elif choice == "2":
        return 100
    elif choice == "3":
        return 50
    else:
        print("Invalid choice. Normal difficulty selected.")
        return 100

def show_menu():
    print("\n===== Fantasy Item Shop =====")
    print("1. Buy Sword - 50 gold")
    print("2. Buy Shield - 30 gold")
    print("3. Buy Potion - 10 gold")
    print("4. Buy Bow - 40 gold")
    print("5. Show Inventory")
    print("6. Sell Item")
    print("7. Work and earn 20 gold")
    print("8. Exit")


def show_inventory(inventory):
    print("\n===== Your Inventory =====")

    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print(item)


def can_buy(gold, price):
    if gold >= price:
        return True
    else:
        return False


def buy_item(gold, inventory, item_name, price):
    if can_buy(gold, price):
        gold = gold - price
        inventory.append(item_name)
        print("You bought", item_name, "successfully!")
    else:
        print("Not enough gold!")

    return gold


def sell_item(gold, inventory):
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        show_inventory(inventory)

        item_name = input("Which item do you want to sell? ")

        if item_name in inventory:
            inventory.remove(item_name)
            gold = gold + 10
            print("You sold", item_name, "for 10 gold!")
        else:
            print("You don't have this item.")

    return gold


def work(gold):
    gold = gold + 20
    print("You worked and earned 20 gold!")
    return gold


player_name = input("What is your name? ")

player_gold = choose_difficulty()

inventory = []

items = ["Sword", "Shield", "Potion", "Bow"]

print(f"Welcome to the game, {player_name}!")
print(f"You have {player_gold} gold and your inventory is empty. Good luck!")

print("\nAvailable items:")

for item in items:
    print(item)


running = True

while running:

    print("\nYour gold:", player_gold)

    show_menu()

    choice = input("\nChoose an option: ")

    match choice:

        case "1":
            player_gold = buy_item(player_gold, inventory, "Sword", 50)

        case "2":
            player_gold = buy_item(player_gold, inventory, "Shield", 30)

        case "3":
            player_gold = buy_item(player_gold, inventory, "Potion", 10)

        case "4":
            player_gold = buy_item(player_gold, inventory, "Bow", 40)

        case "5":
            show_inventory(inventory)

        case "6":
            player_gold = sell_item(player_gold, inventory)

        case "7":
            player_gold = work(player_gold)

        case "8":
            print("Thank you for visiting Fantasy Item Shop!")
            print("Goodbye", player_name, "!")
            running = False

        case _:
            print("Invalid choice. Please try again.")
