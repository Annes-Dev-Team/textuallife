

class Residency:
    def __init__(self, name:str="House", residents:list[int] = [], capacity:int=1, rent:int=500):
        self.name = name
        
        self.residents = residents.copy()
        "List of char ids to be in this house"
        self.capacity = capacity
        "max characters that can possibly be in this house"
        self.rent = rent
        "Periodic rent amount"

    def __repr__(self):
        return f"Residency( {self.residents} max: {self.capacity} rent: {self.rent})"

    def __str__(self):
        return f"""
{self.name}

Capacity: {self.capacity}
Rent: {self.rent}
"""
