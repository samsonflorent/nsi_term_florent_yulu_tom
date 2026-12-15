from vehicule import Vehicule
from colorama import Fore, Style, init

init(autoreset=True)


class Plateau:
    def __init__(self, plateau):
        """Initialise le plateau avec les données du niveau
        ENTRÉE -> plateau : list
        SORTIE -> aucune
        """
        self.plateau = plateau
        self.voitures = []
        self.convertir_en_voitures()
        self.porte = (2, 5)
        self.state = "p"
        
    def __str__(self):
        """Construit une représentation colorée du plateau
        ENTRÉE -> aucune
        SORTIE -> affichage : str
        """
        nuancier = {
            "R": Fore.RED,             # Rouge
            "B": Fore.BLUE,            # Bleu
            "V": Fore.GREEN,           # Vert
            "J": Fore.YELLOW,          # Jaune
            "M": Fore.MAGENTA,         # Magenta
            "C": Fore.CYAN,            # Cyan
            "G": Fore.LIGHTBLACK_EX,   # Gris
            "O": Fore.LIGHTRED_EX,     # Orange approximatif
            "P": Fore.LIGHTMAGENTA_EX, # Rose
            "L": Fore.LIGHTBLUE_EX,    # Bleu clair
            "T": Fore.LIGHTGREEN_EX,   # Vert clair
            "W": Fore.WHITE            # Blanc
        }
        affichage = ""
        # Boucle bornée pour parcourir les 6 lignes du plateau
        for ligne in self.plateau:
            ligne_coloree = []
            # Boucle bornée pour parcourir les 6 éléments de chaque ligne
            for element in ligne:
                case = str(element)
                # Vérifie si la case contient une couleur connue
                if len(case) == 3 and case[0] in nuancier:
                    couleur = nuancier[case[0]]
                    symbole = case[1]
                    str_element = f"{couleur}{symbole}{Style.RESET_ALL} "
                else:
                    str_element = case
                ligne_coloree.append(str_element)
            affichage += " ".join(ligne_coloree) + "\n"
        return affichage

    def ajtvoiture(self, voiture):
        """Ajoute un véhicule au plateau
        ENTRÉE -> voiture : Vehicule
        SORTIE -> aucune
        """
        # Ajoute la voiture puis actualise les cases du plateau
        self.voitures.append(voiture)
        self.actualiser_plateau()

    def suppvoiture(self, voiture):
        """Supprime un véhicule du plateau
        ENTRÉE -> voiture : Vehicule
        SORTIE -> aucune
        """
        # Vérifie que la voiture existe avant de la supprimer
        if voiture in self.voitures:
            self.voitures.remove(voiture)
            self.actualiser_plateau()

    def position(self, voiture):
        """Retourne la position d'un véhicule
        ENTRÉE -> voiture : Vehicule
        SORTIE -> position : tuple
        """
        return (voiture.x, voiture.y)

    
    def mouvementdevoiture(self, voiture, direction, distance : int):
        """Déplace un véhicule si le mouvement est possible
        ENTRÉE -> voiture : Vehicule, direction : str, distance : int
        SORTIE -> resultat : bool
        """
        # Vérifie que la direction correspond à l'orientation
        if voiture.orientation == "H" and direction not in ("D", "G"):
            return False
        if voiture.orientation == "V" and direction not in ("H", "B"):
            return False
        # Initialise les déplacements selon les lignes et les colonnes
        dx, dy = 0, 0
        # Convertit la direction choisie en déplacement horizontal ou vertical
        if direction == "D":
            dy = distance
        elif direction == "G":
            dy = -distance
        elif direction == "B":
            dx = distance
        elif direction == "H":
            dx = -distance
        anciennes_cases = voiture.cases()
        # Boucle bornée pour calculer une nouvelle position pour chaque case du véhicule
        nouvelles_cases = [
            (x + dx, y + dy)
            for x, y in anciennes_cases
        ]
        # Boucle bornée pour vérifier toutes les nouvelles cases du véhicule
        for x, y in nouvelles_cases:
            # Contrôle que la nouvelle case reste dans les limites du plateau
            if not (0 <= x < 6 and 0 <= y < 6):
                return False
            # Contrôle que la nouvelle case n'est pas occupée
            if (x, y) not in anciennes_cases:
                if self.plateau[x][y] != ". ":
                    return False
        # Met à jour les coordonnées du véhicule
        voiture.x += dx
        voiture.y += dy

        # Met à jour l'affichage après le déplacement
        self.actualiser_plateau()
        return True

    def getState(self):
        """Retourne l'état actuel du jeu
        ENTRÉE -> aucune
        SORTIE -> state : str
        """
        return self.state
    
    def sortie(self,voiture):
        """Vérifie si la voiture atteint la sortie
        ENTRÉE -> voiture : Vehicule
        SORTIE -> resultat : bool
        """
        x,y = self.position(voiture)
        # Compare la position de la voiture avec la case de la porte
        if (x,y+1) == self.porte:
            self.suppvoiture(voiture)
            print("bien joué vous avez passé le niveau !")
            self.state = "w"
            return True
        return False

    def actualiser_plateau(self):
        """Réinitialise le plateau puis replace les véhicules
        ENTRÉE -> aucune
        SORTIE -> aucune
        """
        # Boucle bornée pour recréer les 6 lignes du plateau
        self.plateau = [
            [". " for _ in range(6)]
            for _ in range(6)
        ]

        # Boucle bornée pour remettre tous les véhicules sur le plateau
        for voiture in self.voitures:
            # Boucle bornée pour parcourir toutes les cases du véhicule
            for x, y in voiture.cases():
                if 0 <= x < 6 and 0 <= y < 6:
                    self.plateau[x][y] = voiture.couleur + " "
    
    
    def convertir_en_voitures(self):
        """Transforme les données du plateau en objets Vehicule
        ENTRÉE -> aucune
        SORTIE -> aucune
        """
        self.voitures = []
        voitures_trouvees = {}

        # Boucle bornée pour parcourir les 6 lignes du plateau
        for x in range(6):
            # Boucle bornée pour parcourir les 6 colonnes du plateau
            for y in range(6):
                case = str(self.plateau[x][y]).strip()

                if case and case != ".":
                    code = case[:2]

                    # Crée une liste de positions pour chaque code trouvé
                    if code not in voitures_trouvees:
                        voitures_trouvees[code] = []

                    voitures_trouvees[code].append((x, y))

        # Boucle bornée pour analyser chaque véhicule trouvé
        for code, positions in voitures_trouvees.items():

            # Recherche les lignes et colonnes occupées par le véhicule
            lignes = {pos[0] for pos in positions}
            colonnes = {pos[1] for pos in positions}

            # Le véhicule est horizontal si toutes ses cases sont sur une même ligne
            if len(lignes) == 1:
                orientation = "H"
                x = positions[0][0]
                y = min(pos[1] for pos in positions)

            # Le véhicule est vertical si toutes ses cases sont sur une même colonne
            elif len(colonnes) == 1:
                orientation = "V"
                x = min(pos[0] for pos in positions)
                y = positions[0][1]

            else:
                # Signale une position incorrecte pour le véhicule
                raise ValueError(
                    f"Véhicule {code} mal placé : {positions}"
                )

            # La deuxième lettre détermine la catégorie
            if code[1] == "C":
                longueur = 3
            elif code[1] == "V":
                longueur = 2
            else:
                # Signale une catégorie de véhicule inconnue
                raise ValueError(f"Catégorie inconnue : {code}")

            # Vérifie que le nombre de cases correspond à la longueur
            if len(positions) != longueur:
                raise ValueError(
                    f"{code} devrait occuper {longueur} cases, "
                    f"mais en occupe {len(positions)}"
                )

            # Crée l'objet véhicule avec ses caractéristiques
            voiture = Vehicule(
                longueur,
                orientation,
                x,
                y,
                code
            )

            self.voitures.append(voiture)

