# Moes is a resturant with nice menue! 

menue = {"Pizza":99,
         "Hamburger":75,
         "Salad":119,
         "Sandwich":49,
         "Ice cream":29,
         "Coffe":45,
         "Fruit":35}

orders = []

print("Welcome to Moes!")

while True:
    print("Make a choice:")
    print("1. Place new order")
    print("2. Handle order")
    print("0. Quit")

    choice = input(">> ")

    if choice == "0":
        print("Goodbye!!")
        break

    elif choice == "1":
        new_order = []

        while True:
            print("Items to buy: ")
            for menue_item in menue:
                print(menue_item)
            
            new_item = input("Choose item to buy or B to go back or P to place order:")
            new_item = new_item.capitalize()
            
            if new_item == "P":
                if new_order: # ekvivalent med --> if new_order != []:
                    orders.append(new_order)
                    break
                else:
                    print("No items in order, cant process order!")

            elif new_item == "B":
                break

            elif new_item in menue:
                new_order.append(new_item)
                
            else:
                print("Invalid choice!!!")

    elif choice == "2":
        if not orders:
            print("No orders to handle!")
        else:
            order_to_handle = orders.pop(0)

            total_cost = 0
            number_of_items = 0

            for item in order_to_handle:
                price = menue[item]
                total_cost += price # total_cost = total_cost + price
                number_of_items += 1 # number_of_items = number_of_items + 1

            print(f"Total cost for {number_of_items} items is:{total_cost}")
            input("Press enter to pay: ")
            print("Order handled and removed from qeue!")
    else:
        print("Invalid choice!")