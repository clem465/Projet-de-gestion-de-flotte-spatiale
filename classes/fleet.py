from classes.spaceship import Spaceship

class Fleet():
    
    def __init__(self, name):
        self.__name = name
        self.__spaceships = []

    @property
    def _name(self):
        return self.__name

    @_name.setter
    def _name(self, value):
        self.__name = value

    @property
    def _spaceships(self):
        return self.__spaceships

    @_spaceships.setter
    def _spaceships(self, value):
        self.__spaceships = value
    
    def append_spaceship(self, spaceship):
        if len(self.__spaceships) < 15:
            self.__spaceships.append(spaceship)
        else:
            print("La flotte a atteint sa capacité maximale de 15 vaisseaux.")
    
    def statistics(self):
        total_ships = len(self.__spaceships)
        total_members = sum(len(ship.crew) for ship in self.__spaceships)
        role_counts = {}
        for member in self._crew():
            # Compte les occurrences des rôles
            if role in role_counts:
                role_counts[role] += 1
            else:
                role_counts[role] = 1
        # Affiche les statistiques des rôles
        for role, count in role_counts.items():
            print(f"  - {role} : {count} membre(s)")

    def _calculate_average_experience(self):
        experiences = [
            member._experience for ship in self._spaceships for member in ship._crew if hasattr(member, "experience")
        ]
        return sum(experiences) / len(experiences) if experiences else 0
    
    def get_statistiques(self):
        print("Flotte ",self.__name," :")
        print("Nombre total de vaisseau : ",len(self.__spaceships))
        total_membres = 0
        list_exp = []
        role_counts = {}
        for vaisseau in self.__spaceships:
            for member in vaisseau._crew:
                total_membres += 1
                if member._role != "mentalist":
                    list_exp.append(member._experience)
                role = member._role
                role_counts[role] = role_counts.get(role, 0) + 1
        print(f"Nombre total de membres : {total_membres}")
        for role, count in role_counts.items():
            print(f"  - {role} : {count} membre(s)")
        moy = sum(list_exp)/len(list_exp)
        print("Niveau d'expérience moyen des opérateurs : ",moy)
        
        
    
    def to_dict(self):
        if len(self.__spaceships) > 0:
            return {
                "name": self.__name,
                "spaceships": [spaceship.to_dict() for spaceship in self.__spaceships]}
        else :
            return {
                "name": self.__name,
                "spaceships": []}

    @staticmethod
    def from_dict(data):
        fleet = Fleet(data["name"])
        for spaceship_data in data["spaceships"]:
            fleet.append_spaceship(Spaceship.from_dict(spaceship_data))
        return fleet