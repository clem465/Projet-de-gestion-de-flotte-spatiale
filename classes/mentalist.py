from classes.member import Member


class Mentalist(Member):
    
    def __init__(self,first_name,last_name,gender,age):
        super().__init__(first_name, last_name, gender, age)
        self.__role = "mentalist"
        self.__mana = 100

    @property
    def _role(self):
        return self.__role

    @_role.setter
    def _role(self, value):
        self.__role = value

    @property
    def _mana(self):
        return self.__mana

    @_mana.setter
    def _mana(self, value):
        self.__mana = value


    def act(self,member):
        if self.__mana >= 20:
            if member._role == "operateur":
                self.__mana -= 20
                member.act()
                if self.__mana < 0:
                    self.__mana = 0
            else:
                print("Celà n'affecte pas ",member._first_name,)
        else:
            print(f"{self._first_name} n’a pas assez de mana pour influencer {member._first_name}")
    
    def recharge_mana(self):
        self.__mana += 50
        if self.__mana > 100:
            self.__mana = 100
    
    def to_dict(self):
        return {
            "first_name": self._first_name,
            "last_name": self._last_name,
            "gender": self._gender,
            "age": self._age,
            "role": self.__role}

    @staticmethod
    def from_dict(data):
        return Mentalist(
            data["first_name"],
            data["last_name"],
            data["gender"],
            data["age"],
            data["role"])