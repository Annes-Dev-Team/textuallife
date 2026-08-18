import sound
from enum import Enum

next_id = 1

class ShipLevels(Enum):
    "Relationship level constants"
    SHIP_POTFRI = 1
    SHIP_FRIEND = 2
    SHIP_DATE = 3
    SHIP_MARRIED = 4

    SHIP_SIBLING = 5
    SHIP_PARENT = 6
    SHIP_CHILD = 7

    SHIP_EX = 8
    SHIP_ABUSER = 9
    SHIP_VICTIM = 10

class Genders(Enum):
    "Gender constants"
    GEN_NB = 0
    GEN_MALE = 1
    GEN_FMALE = 2

def gennum_tostr(gennum:Genders):
    match gennum:
        case Genders.GEN_MALE:
            return "Male"
        case Genders.GEN_FMALE:
            return "Female"
        case _:
            return "Non-Binary"

class Relationship:
    def __init__(self, level:int, withperson):
        self.level = level
        "Use the SHIP_ constants"
        self.withperson = withperson

class Character:
    def __init__(self, name:str="Person", gender:int = 0, sexuality:set[Genders]=[], pronoun1:str="they", pronoun2:str="them", pronoun3:str="their", age:int = 18):
        "the default is an ace non binary lol"
        global next_id

        self.pronoun1:str = pronoun1
        "Example: they"
        self.pronoun2:str = pronoun2
        "Example: them"
        self.pronoun3:str = pronoun3
        "Example: their"
        self.gender:int = gender
        "Use the GEN_ constants"

        self.sexuality:set[Genders] = sexuality
        "list of genders this char is attracted to."
        self.relationships:list[Relationship] = []
        "list of relationships with others"
        self.name = name
        "name, duh"
        self.age = age
        "0 or above"
        self.money = 5000
        "money in dollars"
        self.id = next_id
        "Unique id that SHOULD NEVER CHANGE"
        
        next_id += 1

    def get_first_spouse(self):
        for i in self.relationships:
            if i.level == ShipLevels.SHIP_MARRIED:
                return i.withperson
        # Gooner!
        return self

    def would_frick(self, other) -> bool:
        if other.gender in self.sexuality:
            return True
        return False

    def die(self):
        print(f"{self.name} has died.")

    def __repr__(self):
        return f"({self.name}: ID: {self.id} Gender: {self.gender} Age: {self.age} ({self.pronoun1}/{self.pronoun2}/{self.pronoun3}) sexuality: {self.sexuality} money: {self.money})"

    def __str__(self):
        rers = ", ".join(gennum_tostr(i) for i in self.sexuality)
        return f"""
Information about {self.name}:

Gender: {gennum_tostr(self.gender)} ({self.pronoun1}/{self.pronoun2}/{self.pronoun3})
Age: {self.age}

Attracted to: {rers}
Money: ${self.money}

Unique ID: {self.id}
"""
