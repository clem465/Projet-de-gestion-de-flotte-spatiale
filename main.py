import json
from random import randint

from classes.operator import Operator
from classes.mentalist import Mentalist
from classes.spaceship import Spaceship
from classes.fleet import Fleet


def selecte_ship(fleet:Fleet)-> object:
            print("Liste des vaisseaux :")
            for ships in fleet._spaceships :
                print("    ",ships._name)
            choice_spaceship = input("Veuillez choisir un vaisseau : ")
            for ships in fleet._spaceships :
                if ships._name == choice_spaceship :
                    print("")
                    return ships
                
def selecte_member(ship:Spaceship,fleet:Fleet)->object:
    print("Liste des membres du",ship._name,":")
    for member in ship._crew:
        print("    ",member._first_name," ",member._last_name)
    memb = input("choisissez le nom d'un membre : ")
    for member in ship._crew:
        if member._last_name == memb:
            return member
    print("Le membre n'éxiste pas")

def create_spaceship():
    name = input("Veuillez entrer un  nom pour le nouveau vaisseau : ")
    shipType = input("Veuillez choisir le type de vaisseau : ")
    spaceship = Spaceship(name, shipType)
    return spaceship

def create_member():
    first_name = input("Veuillez entrer un nouveau prénom : ")
    last_name = input("Veuillez entrer un nouveau nom : ")
    gender = input("Veuillez entrer un genre : ")
    age = input("Veuillez entrer son age : ")
    condition = True
    while condition:
        choice = input("Mentalist ou Operator : ")
        choice.lower()
        if choice == "mentalist":
            member = Mentalist(first_name,last_name,gender,age)
            condition = False
        elif choice == "operator":
            role = input("Veuillez lui donner un role : ")
            member = Operator(first_name,last_name,gender,age,role)
            condition = False
        else :
            print("Le choix n'est pas correcte")
    return member

def save_data(fleet, file_name):
    """
    Sauvegarde les données d'une flotte dans un fichier JSON.
    """
    try:
        fleet_dict = fleet.to_dict()     # Convertir l'objet Fleet en dictionnaire
        with open(file_name, "w", encoding="utf-8") as file:    # Sauvegarder dans un fichier JSON
            json.dump(fleet_dict, file, indent=4, ensure_ascii=False)
        print(f"La flotte a été sauvegardée dans {file_name}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")
        
def load_data(file_name):
    """
    Charge les données d'une flotte à partir d'un fichier JSON et recrée les objets correspondants.
    """
    try:
        with open(file_name, 'r', encoding='utf-8') as file:    # Charger les données JSON depuis le fichier
            data = json.load(file)
        if "name" not in data or "spaceships" not in data:         # Vérifie que les clés principales existent
            raise ValueError("Le fichier JSON ne contient pas les clés nécessaires : 'name' et 'spaceships'.")
        fleet = Fleet(data["name"])        # Reconstruit l'objet Fleet
        for spaceship_data in data["spaceships"]:        # Parcourt les vaisseaux
            spaceship = Spaceship(spaceship_data["name"], spaceship_data["shipType"])   # Reconstruit un objet Spaceship
            for member_data in spaceship_data["crew"]:            # Parcourt les membres d'équipage
                if member_data["role"] == "mentaliste":     # Reconstruit un objet Mentalist
                    member = Mentalist( 
                        member_data["first_name"],
                        member_data["last_name"],
                        member_data["gender"],
                        member_data["age"])
                else:       # Reconstruit un objet Operator
                    member = Operator( 
                        member_data["first_name"],
                        member_data["last_name"],
                        member_data["gender"],
                        member_data["age"],
                        member_data["role"])
                spaceship.append_member(member) 
            fleet.append_spaceship(spaceship)
        print(f"Les données de la flotte ont été chargées depuis le fichier : {file_name}.")
        return fleet
    except FileNotFoundError:
        print(f"Le fichier {file_name} est introuvable.")
    except ValueError as ve:
        print(f"Erreur de validation : {ve}")
    except Exception as e:
        print(f"Erreur lors du chargement des données : {e}")

def event(fleet,value1):
    if value1 == 0:
        spaceship = 0
        value2 = randint(0,1)
        if value2 == 0:
            print("Attaque ennemie !!!")
            spaceship == randint(0,len(fleet._spaceships))
            fleet._spaceships[spaceship]._condition = "endomagé"
            print("Le vaisseau ",fleet._spaceships[spaceship]," est endomagé")
        else :
            print("Vous avez du renford !!!")
            spaceship == randint(0,len(fleet._spaceships))
            if len(spaceship._crew) < 10:
                new_member = create_member()
                if new_member:
                        spaceship.append_member(new_member)
                        print(f"{new_member._first_name} {new_member._last_name} a été ajouté à l'équipage de {spaceship._name}.")
    else:
        for vaisseau in fleet._spaceships:
            if vaisseau._condition == "endomagé":
                for member in vaisseau._crew:
                    if member._role == "technicien":
                        repair = randint(0,1)
                        if repair == 1:
                            fleet._spaceships[vaisseau]._condition = "opérationnel"
                            print("Le vaisseau ",vaisseau._name," est opérationnel")
                        

def main():
    list_fleet = []
    fleet_name = input("Veuillez choisir un nom pour la flotte :")
    fleet = Fleet(fleet_name)
    list_fleet.append(fleet)
    
    bayta = Spaceship("Bayta", "marchand")
    tayca = Spaceship("Tayca", "marchand")
    gaal_dornick = Operator("Gaal","Dornick","femme","34","technicien")
    clement = Operator("Clément","Hubert","homme","18","commandant")
    leno = Operator("Leno","Barafon","homme","18","pilote")
    kiko = Mentalist("kiko","Lamano","homme","21")

    tayca.append_member(gaal_dornick)
    tayca.append_member(clement)
    tayca.append_member(leno)
    tayca.append_member(kiko)
    tayca.append_member(gaal_dornick)
    tayca.append_member(clement)
    tayca.append_member(leno)
    tayca.append_member(kiko)
    
    fleet.append_spaceship(bayta)
    fleet.append_spaceship(tayca)
        
    while True:
        value = randint(0,4)
        event(fleet,value)
        print("")
        print("====== Gestion de la flotte : ",fleet._name," ======")
        print("[1] Renommer la flotte")
        print("[2] Ajouter un vaisseau à la flotte")
        print("[3] Ajouter un membre d'équipage")
        print("[4] Supprimer un membre d'équipage")
        print("[5] Afficher les information d'un équipage")
        print("[6] Vérifier la préparation d'un vaisseau")
        print("[7] Sauvegarder la flotte sur un fichier .json")
        print("[8] Charger une flotte depuis un fichier .json")
        print("[9] Créer une flotte")
        print("[10] Changer de flotte")
        print("[11] Quitter")
        choice = input("Choisisser une option : ")
        
                
        match choice:
            case "1":
                new_fleet_name = input("Veuillez choisir un nouveau nom de la flotte : ")
                fleet._name(new_fleet_name)
                print("Le nouveau nom de la flotte est : ",fleet.get_name)
                
            case "2":
                spaceship = create_spaceship()
                fleet.append_spaceship(spaceship)
                print(f"Le vaisseau '{spaceship._name}' a bien été ajouté à la flotte.")

            case "3":
                spaceship = selecte_ship(fleet)
                if spaceship:
                    member = create_member()
                    if member:
                        spaceship.append_member(member)
                        print(f"{member._first_name} {member._last_name} a été ajouté à l'équipage de {spaceship._name}.")
             
            case "4":
                spaceship = selecte_ship(fleet)
                member = selecte_member(spaceship,fleet)
                if member :
                    spaceship.remove_member(member._last_name)
                    print(f"Le membre a été retiré de l'équipage de {spaceship._name}.")
                else:
                    print("Une erreur est survenue")
                
            case "5":
                if len(fleet._spaceships) > 0:
                       fleet.get_statistiques()
                else:
                    print("La flotte ne possède aucun vaisseau")
                    
            case "6":
                # Vérifie s'il y a au moins un vaisseau dans la flotte
                if len(fleet._spaceships) >= 1:
                    spaceship = selecte_ship(fleet)  # Sélectionne un vaisseau
                    if spaceship:  # Vérifie que le vaisseau sélectionné existe
                        prepa = spaceship.check_preparation()  # Appelle la méthode correctement
                        if prepa:
                            print(f"Le vaisseau '{spaceship._name}' est prêt pour le départ.")
                        else:
                            print(f"Le vaisseau '{spaceship._name}' n'est pas prêt.")
                    else:
                        print("Le vaisseau sélectionné ne correspond à aucun vaisseau.")
                else:
                    print("La flotte ne possède aucun vaisseau.")
                    
            case "7":
                file_name = input("Entrez le nom du fichier que vous voulez donner au fichier : ")
                if not file_name.endswith(".json"):
                    file_name += ".json"
                save_data(fleet, file_name)
                
            case "8":
                file_name = input("Veuillez entrer le nom du fichier à charger : ")
                if not file_name.endswith(".json"):
                    file_name += ".json"
                load_fleet = load_data(file_name)
                list_fleet.append(load_fleet)
            case "9":
                 new_fleet_name = input("Choisissez un nom pour la nouvelle flotte : ")
                 new_fleet = Fleet(new_fleet_name)
                 list_fleet.append(new_fleet)
                 
            case "10":
                print("Liste des flottes :")
                for flotte in list_fleet:
                    print("    ",flotte._name)
                choice_fleet = input("Choisissez une flotte : ")
                for flotte in list_fleet:
                    if flotte._name == choice_fleet:
                        fleet = flotte
                if fleet._name != choice_fleet:
                    print("La flotte sélectionnée n'éxiste pas")
            
            case "11":
                print("Au revoir !")
                break

if __name__ == "__main__":
    main()
