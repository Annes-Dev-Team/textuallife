import os

import pygame.mixer as pm

import sound, character, bundle, safe, residency

import pickle,time # PICKLE TIME

userdata = {
    "chars":[],
    "residencies":[],
    "username":"User",
    "nextcharid":character.next_id
}

def getcharbyid(id):
    for i in userdata['chars']:
        if id == i.id:
            return i
    return userdata['chars'][0]

def getresidencybycharid(id) -> residency.Residency | None:
    for i in userdata['residencies']:
        if id in i.residents:
            return i
    return None

picklefilename = bundle.get_resource("save.pkl")

killsound:pm.Sound
destroysound:pm.Sound

def savegame():
    userdata['nextcharid']=character.next_id
    with open(picklefilename, "wb") as f:
        pickle.dump(userdata, f)

def loadgame():
    global userdata
    with open(picklefilename, "rb") as f:
        a = pickle.load(f)
    userdata = a
    character.next_id = userdata['nextcharid']

def newgame():
    userdata["username"] = input("Username: ")
    savegame()

    print("\nWelcome to TextualLife!")

    print("Create your first Character!")
    createcharacter()

def createcharacter():
    ere = character.Character()
    ere.name = input("Name: ")
    ere.gender = character.Genders(safe.safe_int(input("""Gender

0: nonbinary
1: male
2: female

(Choose a number)
> """)))
    ere.pronoun1 = input("1st pronoun (example: they): ")
    ere.pronoun2 = input("2nd pronoun (example: them): ")
    ere.pronoun3 = input("3rd pronoun (example: their): ")

    ere.age =safe.safe_int(input("Age: "))
    ere.age = (ere.age + 2**63) % 2**64 - 2**63

    ere.sexuality = set(character.Genders(safe.safe_int(i)) for i in input("""What genders should this character be attracted to?

type a list of genders 0-2 seperated by space:

> """).split())
    
    userdata["chars"].append(ere)
    savegame()

def createresidency():
    ere = residency.Residency()
    ere.name = input("House Name: ")
    ere.capacity = safe.safe_int(input("House capacity: "))
    userdata['residencies'].append(ere)
    savegame()

oopa = True

def gamemainmenu():
    global oopa,killsound
    print("Events: ")
    print()
    ae = safe.safe_int(input("""What will you do?

1. characters
2. manage residency
3. quit
> """))
    match ae:
        case 1: # characters
            print("0: create a new character")
            print("All characters:\n")
            o = 0
            for i in userdata['chars']:
                o += 1
                print(f"{o}. {i.name}")
            er = safe.safe_int(input("\n> "))

            if er == 0:
                createcharacter()
                return

            cok:character.Character = userdata['chars'][er - 1]
            print("\n\n")
            print(cok)
            print(f"""
What will you do with {cok.pronoun2}?

1. kill {cok.pronoun2}

""")
            choice = safe.safe_int(input("> "))
            match choice:
                case 1:
                    userdata['chars'].remove(cok)
                    print("How dare you.")
                    sound.play_sound(killsound)
                    savegame()

        case 2: # houses
            print("0: create a new house")
            print("All houses:\n")
            o = 0
            for i in userdata['residencies']:
                o += 1
                print(f"{o}. {i.name}")
            er = safe.safe_int(input("\n> "))

            if er == 0:
                createresidency()
                return

            # house options
            cok:residency.Residency = userdata['residencies'][er - 1]
            print("\n\n")
            print(cok)
            print("Residents:")
            for i in cok.residents:
                print(getcharbyid(i).name)
            print(f"""
What will you do with this house?

1. Destroy it
2. Move a Resident into it

""")
            choice = safe.safe_int(input("> "))
            match choice:
                case 1:
                    userdata['residencies'].remove(cok)
                    print("House destroyed.")
                    sound.play_sound(destroysound)
                    savegame()

                case 2:
                    print("Which one?\n")
                    o = 0
                    for i in userdata['chars']:
                        o += 1
                        print(f"{o}. {i.name}")
                    er = safe.safe_int(input("\n> "))

                    bal:character.Character = userdata['chars'][er - 1]

                    if len(cok.residents) >= cok.capacity:
                        print("This house has already reached the max amount of people!")
                        return

                    # move outta existing house
                    ea = getresidencybycharid(bal.id)
                    if ea:
                        ea.residents.remove(bal.id)

                    cok.residents.append(bal.id)
                    cok.residents = list(set(cok.residents))
                    print(f"{bal.name} (ID: {bal.id}) has moved into {cok.name}.")
                    savegame()

        case 3: #quit
            oopa = False
    
def main():
    global killsound,destroysound
    pm.init()

    killsound = pm.Sound(bundle.get_resource("kill.mp3"))
    destroysound = pm.Sound(bundle.get_resource("destroy.mp3"))

    if not os.path.exists(picklefilename):
        newgame()

    loadgame()

    print(f"\nHello, {userdata['username']}!")
    while oopa:
        gamemainmenu()
        #print("\033[H\033[J", end="") #clear the console
    
    pm.quit()

if __name__ == "__main__":
    main()
