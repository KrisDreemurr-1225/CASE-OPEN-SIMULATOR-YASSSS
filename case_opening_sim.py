import time

import random

money = 50

case_price_normal = 10

case_price_knife = 25

inventory = []

case_normal = ["kukri knife night stripe", "usp-s silent shot", "awp ice coaled", "navaja knife stained", "awp printstream", "ak-47 night wish", "ak-47 slate", "mp9 bee-tron", "glock-18 shinobu"]

case_knife = ["bayonet lore", "ursus knife", "falchion knife autotronic", "survival knife scorched"]

def opening_normal():

    global money, case_price_normal

    ask_for_normal = int(input("""Wanna open the normal case for 10 money?
    1. Yes
    2. No """))
    if ask_for_normal == 1:
        money -= case_price_normal

        random_scheiBe = random.choice(case_normal)

        inventory.append(random_scheiBe)
        print("Congrats! You've gotten,", random_scheiBe)

    elif ask_for_normal == 2:
        print("bro wHYYYY")

    else:
        print("huh?? I need 1 or 2!!")


def opening_knife():
    global money, case_price_knife

    ask_for_elite = int(input("""Wanna open the knife case for 25 money?
    1. Yes
    2. No """))
    if ask_for_elite == 1:
        money -= case_price_knife

        random_scheiSe = random.choice(case_knife)

        inventory.append(random_scheiSe)
        print("Congrats! You've gotten,", random_scheiSe)

    elif ask_for_elite == 2:
        print("bro whyyy")

    else:
        print("huh?? I need 1 or 2!!")


def inventory_open():

    global money

    print(inventory)

    time.sleep(2)

    sell_item = input("Wanna sell any items? Just write its name there! ").lower()

    if sell_item in inventory:
        inventory.remove(sell_item)

        if sell_item == "kukri knife night stripe":
            money += 30

        elif sell_item == "usp-s silent shot":
            money += 10

        elif sell_item == "awp ice coaled":
            money += 20

        elif sell_item == "navaja knife stained":
            money += 10

        elif sell_item == "awp printstream":
            money += 20

        elif sell_item == "ak-47 night wish":
            money += 20

        elif sell_item == "ak-47 slate":
            money += 10

        elif sell_item == "mp9 bee-tron":
            money += 10

        elif sell_item == "glock-18 shinobu":
            money += 20

        elif sell_item == "falchion knife autotronic":
            money += 30

        elif sell_item == "bayonet lore":
            money += 25

        elif sell_item == "ursus knife":
            money += 20

        elif sell_item == "survival knife scorched":
            money += 30

        else:
            print("well, I guess this means no!")

        print("Now you've gotten", money)



def what_to_do_next():
    if money >= 25:
        ask_for_eliteee = int(input("""You can do anything!
        1. Open elite-knife case
        2. Open normal case
        3. Open inventory """))
        if ask_for_eliteee == 1:
            opening_knife()
        elif ask_for_eliteee == 2:
            opening_normal()
        elif ask_for_eliteee == 3:
            inventory_open()

    elif money >= 10:
        ask_smth = int(input("""You can only open a basic case! Wanna open it or see the inventory?
        1. Open case
        2. See the inventory """))
        if ask_smth == 1:
            opening_normal()
        elif ask_smth == 2:
            inventory_open()


    else:
        print("You are broken af, lmao! Here's your inventory so you may sell smth!")
        inventory_open()

print("This is cs2-open cases simulator! Enjoy I guess!")
time.sleep(3)

while True:

    print("Your current amount of money is", money)

    time.sleep(2)

    what_to_do_next()

