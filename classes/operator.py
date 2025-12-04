from classes.member import Member

class Operator(Member):
    def __init__(self,first_name,last_name,gender,age,role):
        super().__init__(first_name, last_name, gender, age)
        self.__role = role
        self.__experience = 0

    @property
    def _role(self):
        return self.__role

    @_role.setter
    def _role(self, value):
        self.__role = value

    @property
    def _experience(self):
        return self.__experience

    @_experience.setter
    def _experience(self, value):
        self.__experience = value

    def act(self):
        if self.__role == "consierge":
            print(self._first_name," ",self._last_name," nettoie le vaisseau.")
        elif self.__role == "pilote":
            print(self._first_name," ",self._last_name," pilote le vaisseau")
        elif self.__role == "technicien":
            print(self._first_name," ",self._last_name,"répare le vaisseau")
        else:
            print(self._first_name," ",self._last_name,"se repose dans le vaisseau")
        self.gain_experience()
            
    
    def gain_experience(self):
        self.__experience += 1

    def to_dict(self):
        return {
            "first_name": self._first_name,
            "last_name": self._last_name,
            "gender": self._gender,
            "age": self._age,
            "role": self.__role}

    @staticmethod
    def from_dict(data):
        return Operator(
            data["first_name"],
            data["last_name"],
            data["gender"],
            data["age"],
            data["role"])