from classes.operator import Operator
from classes.mentalist import Mentalist

class Spaceship():
    
    def __init__(self, name, shipType):
        self.__name = name
        self.__shipType = shipType
        self.__crew = []
        self.__condition = "opérationnel"

    @property
    def _name(self):
        return self.__name

    @_name.setter
    def _name(self, value):
        self.__name = value

    @property
    def _shipType(self):
        return self.__shipType

    @_shipType.setter
    def _shipType(self, value):
        self.__shipType = value

    @property
    def _crew(self):
        return self.__crew

    @_crew.setter
    def _crew(self, value):
        self.__crew = value

    @property
    def _condition(self):
        return self.__condition

    @_condition.setter
    def _condition(self, value):
        self.__condition = value

    def append_member(self,member):
        if len(self.__crew) < 10 :
            self.__crew.append(member)
        else :
            print("Capacitée maximale de l'équipage atteinte")
            
    def remove_member(self,last_name):
        for member in self.__crew:
            if last_name == member._last_name:
                self.__crew.remove(member)
                return
        print("Le nom de famille saisi ne correspond à aucun membre d'équipage.")
    
    def check_preparation(self):
        """
        Vérifie si le vaisseau est prêt pour le départ :
        - L'équipage doit avoir au moins 2 membres.
        - Il doit y avoir au moins un pilote et un technicien dans l'équipage.
        """
        if len(self.__crew) < 2:
            print("L'équipage n'est pas assez grand.")
            return False
        has_mentalist = False
        has_pilot = False
        has_technician = False
        for membre in self.__crew:
            if membre._role == "metalist":
                if membre._mana >= 50:
                    has_mentalist = True
            elif membre._role == "pilote":
                has_pilot = True
            elif membre._role == "technicien":
                has_technician = True
            if has_pilot and has_technician and has_mentalist:
                return True
        print("Le vaisseau n'a pas de pilote, de technicien ou bien un mentalist avec au moin 50 de mana.")
        return False
    
    def display_crew(self):
        print(f"Équipage du vaisseau {self.__name} :")
        for member in self.__crew:
            print("- ",member._first_name," ",member._last_name," est un.e ",member._gender," de ",member._age,"ans au role de ",member._role)
            
    def to_dict(self):
        if len(self.__crew) > 0:
            return{
                "name": self.__name,
                "shipType": self.__shipType,
                "crew": [member.to_dict() for member in self.__crew]}
        else:
            return{
                "name": self.__name,
                "shipType": self.__shipType,
                "crew": []}

    @staticmethod
    def from_dict(data):
        spaceship = Spaceship(data["name"], data["shipType"])
        for member_data in data["crew"]:
            if member_data["role"] == "mentaliste":
                spaceship.append_member(Mentalist.from_dict(member_data))
            else:
                spaceship.append_member(Operator.from_dict(member_data))
        return spaceship