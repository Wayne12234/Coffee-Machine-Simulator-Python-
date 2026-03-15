MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,    # ml
            "milk": 0,      # ml
            "coffee": 18    # grams
        },
        "cost": 1.5         # dollars
    },
    "latte": {
        "ingredients": {
            "water": 200,   # ml
            "milk": 150,    # ml
            "coffee": 24    # grams
        },
        "cost": 2.5
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,   # ml
            "milk": 100,    # ml
            "coffee": 24    # grams
        },
        "cost": 3.0
    }
}

resources = {
    "water": 300,    # ml
    "milk": 200,     # ml
    "coffee": 100,   # grams
    "money": 0.0     # dollars
}

def get_input():
    user_choice = input("What would you like to have ? (cappuccino/latte/espresso) : ").lower()
    if user_choice == "report":
        print(f"Water: {resources['water']}")
        print(f"Milk: {resources['milk']}")
        print(f"Coffee: {resources['coffee']}")
    elif user_choice == "off":
        print("Machine is off now")   
    return user_choice 

drink = get_input()
print(f"You chose {drink}")

def check_resources(drink):
    for ingredient in MENU[drink]["ingredients"]:
        if MENU[drink]["ingredients"][ingredient] > resources[ingredient]:
            print("Resources arent enough\n")
            return False
        return True

if check_resources(drink):
    print(f"Making your drink {drink} now. \n")

def get_money(drink):
    cost = MENU[drink]["cost"]
    print(f"{drink} costs {cost} $")
    inserted_money = int(input("Inserted the money (use only dollars) : "))

    if inserted_money < cost:
        print("Sorry, not enough funds ,  money returned ")
        return False
    else:
        change = abs(round(inserted_money - cost , 2))
        print(f"Here's your {change} $")
        return True
              
if get_money(drink):
    print(f"Here's your {drink}, have a good day ! ")






                