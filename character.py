import sound
from enum import IntEnum

next_id = 1

class ShipLevels(IntEnum):
    "Relationship level constants (S = relationship score)"
    SHIP_POTFRI = 1
    "S >= 0"
    SHIP_FRIEND = 2
    'S >= 5'
    SHIP_DATE = 3
    'S >= 100 and both sexualities match'

    SHIP_MARRIED = 4
    "S >= 300 and can afford marriage and dating for 50 days"

    SHIP_SIBLING = 5
    SHIP_PARENT = 6
    SHIP_CHILD = 7

    SHIP_EX = 8
    "Divorced or broke up"
    SHIP_ABUSER = 9
    SHIP_VICTIM = 10
    SHIP_CRUSHER = 11
    "S >= 75 and the crusher's sexuality matches"

class Genders(IntEnum):
    "Gender constants"
    GEN_NB = 0
    GEN_MALE = 1
    GEN_FMALE = 2

def get_opposite_of_gender(gender:Genders) -> Genders:
    match gender:
        case Genders.GEN_MALE:
            return Genders.GEN_FMALE

        case Genders.GEN_FMALE:
            return Genders.GEN_MALE

        case _:
            return Genders.GEN_NB

def gennum_tostr(gennum:Genders):
    match gennum:
        case Genders.GEN_MALE:
            return "Male"
        case Genders.GEN_FMALE:
            return "Female"
        case _:
            return "Non-Binary"

class Relationship:
    def __init__(self, types:set[ShipLevels], withperson:int, score:int=10):
        self.types = types
        "set of relationship types"
        self.score = score
        "Relationship score"
        self.withperson = withperson
        "With character ID"

    def __repr__(self):
        return f"Relationship(types: {self.types} score: {self.score}, withperson: {self.withperson})"

    def __eq__(self, other):
        if not isinstance(other, Relationship):
            return NotImplemented

        return (
            self.withperson == other.withperson
            and self.score == other.score
            and self.types == other.types
        )

    def __hash__(self):
        return hash((
            self.withperson,
            self.score,
            frozenset(self.types)
        ))

class Character:
    def __init__(self, name:str="Person", gender:int = 0, sexuality:set[Genders]={}, pronoun1:str="they", pronoun2:str="them", pronoun3:str="their", age:int = 18, money:int = 5000):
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

        self.sexuality:set[Genders] = sexuality.copy()
        "list of genders this char is attracted to."
        self.relationships:set[Relationship] = set()
        "list of relationships with others"
        self.name = name
        "name, duh"
        self.age = age
        "0 or above"
        self.money = money
        "money in dollars"
        self.id = next_id
        "Unique id that SHOULD NEVER CHANGE"
        
        next_id += 1

    def export(self):
        return {
            "gender":int(self.gender),
            "pronouns":[self.pronoun1, self.pronoun2, self.pronoun3],
            "name":self.name,
            "age":self.age,
            "money":self.money,
            "sexuality":[int(gender) for gender in self.sexuality]
        }

    @staticmethod
    def importt(data:dict):
        return Character(
            data['name'],
            Genders(data['gender']),
            {Genders(value) for value in data["sexuality"]},
            data['pronouns'][0],data['pronouns'][1],data['pronouns'][2],
            data['age'], data['money']
        )

    def knows(self, other):
        return any(r.withperson == other.id for r in self.relationships)

    def get_first_spouse(self):
        for i in self.relationships:
            if i.level == ShipLevels.SHIP_MARRIED:
                return i.withperson
        # Gooner!
        return self.id

    def would_frick(self, other) -> bool:
        if other.gender in self.sexuality:
            return True
        return False

    def can_have_baby(self, other) -> bool:
        if other.gender == get_opposite_of_gender(self.gender):
            return True
        return False

    def die(self):
        print(f"{self.name} has died.")

    def __repr__(self):
        return f"({self.name}: ID: {self.id} Gender: {self.gender} Age: {self.age} ({self.pronoun1}/{self.pronoun2}/{self.pronoun3}) sexuality: {self.sexuality} money: {self.money} relations: {self.relationships})"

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
