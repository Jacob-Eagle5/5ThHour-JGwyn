#Name: Jacob Gwyn
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

Hero_Turn = False
Enemy_Turn = False
d20 = [random.randint(1,20), random.randint(1,20)]
Hero_init = d20[0] + partyDict["Laezel"]["Init"]
Enemy_init = d20[1] + enemyDict["Troll"]["Init"]

print("Laezel init:", Hero_init)
print("Troll init:", Enemy_init)
print("-----------------------")
if Hero_init == Enemy_init:
    print("Laezel turn")
    Hero_Turn = True
elif Enemy_init > Hero_init:
    print("Troll turn")
    Enemy_Turn = True
else:
    print("Laezel turn")
    Hero_Turn = True
# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

#Equation d20 + attack/dmg = AC ---> HP - Dmg
Hero_20D = random.randint(1, 20)
Enemy_20D = random.randint(1, 20)

Hero_Equation = Hero_20D + partyDict["Laezel"]["AtkMod"]
Enemy_Equation = Enemy_20D + enemyDict["Troll"]["AtkMod"]

while partyDict["Laezel"]["HP"] > 0 and enemyDict["Troll"]["HP"] > 0:


    Hero_20D = random.randint(1, 20)
    Enemy_20D = random.randint(1, 20)

    Hero_Equation = Hero_20D + partyDict["Laezel"]["AtkMod"]
    Enemy_Equation = Enemy_20D + enemyDict["Troll"]["AtkMod"]

    if Enemy_Turn == True:

        if Enemy_20D == 20:
            partyDict["Laezel"].update({"HP": partyDict["Laezel"]["HP"] - (Enemy_Equation * 2)})
            print("Hero's HP:", partyDict["Laezel"]["HP"], "Troll Critical DMG:", Enemy_Equation)

        elif Enemy_Equation >= partyDict["Laezel"]["AC"]:
            partyDict["Laezel"].update({"HP" : partyDict["Laezel"]["HP"] - Enemy_Equation})
            print("Hero's HP:", partyDict["Laezel"]["HP"], "Troll DMG:", Enemy_Equation)

        elif Enemy_20D == 1:
            print("Enemy Miss!")


        else:
            print("Enemy Miss!")

    if partyDict["Laezel"]["HP"] < 0 and enemyDict["Troll"]["HP"] < 0:
        break
    time.sleep(1)
    Enemy_Turn = False
    Hero_Turn = True

    if Hero_Turn == True:

        if Hero_20D == 20:
            enemyDict["Troll"].update({"HP": enemyDict["Troll"]["HP"] - (Hero_Equation * 2)})
            print("Hero's Critical DMG", Hero_Equation, enemyDict["Troll"]["HP"])


        elif Hero_Equation >= enemyDict["Troll"]["AC"]:
            enemyDict["Troll"].update({"HP": enemyDict["Troll"]["HP"] - Hero_Equation})
            print("Hero's DMG:", Hero_Equation, "Troll HP:", enemyDict["Troll"]["HP"])

        elif Hero_20D == 1:
            print("Hero miss")
        else:
            print("Hero Miss!")

    if partyDict["Laezel"]["HP"] < 0 and enemyDict["Troll"]["HP"] < 0:
        break

    Hero_Turn = False
    Enemy_Turn = True


    time.sleep(1)



# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.
