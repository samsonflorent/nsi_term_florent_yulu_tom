"""Programme principal du jeu Rush Hour."""

import plateau

def demander_input(question):
    """Demande une réponse à l'utilisateur puis efface la ligne saisie
    ENTRÉE -> question : str
    SORTIE -> reponse : str
    """
    print("\033[2K", end="")  # Efface la ligne actuelle
    reponse = input(question)
    print("\033[1A\033[2K", end="")  # Remonte et efface la ligne
    return reponse

def display_menu():
    """Affiche les choix disponibles dans le menu principal
    ENTRÉE -> aucune
    SORTIE -> aucune
    """
    print("""
╔══════════════════════════════════════╗
║                                      ║
║             RUSH HOUR                ║
║                                      ║
╠══════════════════════════════════════╣
║                                      ║
║          1. Jouer                    ║
║          2. Choisir un niveau        ║
║          3. Instructions             ║                
║          4. Quitter                  ║
║                                      ║
╚══════════════════════════════════════╝
""")

def play_game(p, numero):
    """boucle principale du jeu
    ENTRÉE -> p : plateau.Plateau, numero : int
    SORTIE -> aucune
    """
    # s permet de continuer la partie jusqu'à la victoire
    s = True
    # coups compte chaque déplacement valide effectué par le joueur
    coups = 0
    while s == True:
        # Affiche l'état actuel du plateau avant chaque tour
        print(f"\nNiveau {numero} \n{p}")
        userCarChoiceInput = demander_input("Quelle vehicule voulez vous sélectionner (v : voiture, c : camion) : ").lower()
        if userCarChoiceInput not in ["v", "c"]:
            print("Type de véhicule invalide.")
            continue
        userColorChoiceInput = demander_input("De quelle couleur est votre vehicule (Rouge : R, Bleu : B, Jaune : J, Orange : O, ... et ainsi de suite, ? : liste des caractères/couleurs ) : ").upper()
        if userColorChoiceInput == "?":
            print("R -> Rouge \nB->Bleu \nV->Vert \nJ->Jaune \nM->Magenta \nC->Cyan \nG->Gris \nO->Orange \nP->Rose")
            continue
        # Recherche le véhicule correspondant à la couleur et au type saisis
        vehicule_selectionne = None
        # Parcours les véhicules du plateau
        for voiture in p.voitures:
            # On vérifie la couleur
            if voiture.couleur[0] != userColorChoiceInput:
                continue
            # On vérifie le type
            if userCarChoiceInput == "v" and voiture.taille == 2:
                vehicule_selectionne = voiture
                break
            elif userCarChoiceInput == "c" and voiture.taille == 3:
                vehicule_selectionne = voiture
                break
        if vehicule_selectionne is None:
            print("Aucun véhicule correspondant trouvé.")
            continue

        #La ligne en Dessous est un test pour savoir quelle voiture est séléctionnée
        #print(vehicule_selectionne.afficher())

        direction = demander_input(
            "Dans quelle direction voulez-vous le déplacer "
            "(haut:H, bas:B, gauche:G, droite:D) ? "
        ).upper()

        # Les seules directions acceptées sont les initiales haut, bas, gauche et droite
        directions = ["D","G","H","B"]
        
        if direction not in directions:
            print("Direction invalide.")
            continue
        # Demande une distance strictement positive avant de déplacer le véhicule
        nDistance = 0
        while nDistance == 0 :
            ReponseNDistance = demander_input("De combien de cases deplacer le véhicule : ")
            if ReponseNDistance.isdigit() and int(ReponseNDistance) > 0:
                nDistance = int(ReponseNDistance)
                continue
            else:
                print("Prenez un nombre plus grand que 0 svp")

        # Le plateau vérifie si le mouvement est possible
        if p.mouvementdevoiture(vehicule_selectionne,direction,nDistance):
            print("Déplacement réussi !")
            print(f"\n{p}")
            coups += 1
            print(f"\n\n\nNombre de coups : {coups}")
            # La victoire concerne seulement la voiture rouge de type voiture
            if userColorChoiceInput == "R" and userCarChoiceInput == "v":
                if p.sortie(vehicule_selectionne):
                    print(r"""  
                                                           .''.       
                               .''.      .        *''*    :_\/_:     . 
                              :_\/_:   _\(/_  .:.*_\/_*   : /\ :  .'.:.'.
                          .''.: /\ :   ./)\   ':'* /\ * :  '..'.  -=:o:=-
                         :_\/_:'.:::.    ' *''*    * '.\./.' _\(/_'.':'.'
                         : /\ : :::::     *_\/_*     -= o =-  /)\    '  *
                          '..'  ':::'     * /\ *     .'/.\.'.   '
                                           *..*         :
                               
                                
                        """)
                    print(f"Bravo tu as gagné le niveau {numero} en {coups} coups !")
                    reponseNextLevel = input("Voulez vous passer au niveau suivant ? (o/n) : ").lower()
                    # Arrête la boucle de la partie en cours
                    s = False
                    if reponseNextLevel == "o":
                        if numero == 40:
                            print("Félicitations ! Vous avez terminé tous les niveaux disponibles.")
                            break
                        # Charge directement le niveau suivant
                        p = charger_niveau(numero+1)
                        play_game(p, numero+1)                 
        else:
            print("Déplacement impossible !")
        
def main():
    """Execute la fonction principale du jeu
    ENTRÉE -> aucune
    SORTIE -> aucune
    """
    while True: # Boucle infinie pour permettre à l'utilisateur de revenir au menu après chaque partie
        # Affiche le menu puis attend le choix de l'utilisateur
        display_menu()
        choice = input("Votre choix : ")
        if choice == "1":
            # Le premier choix lance automatiquement le niveau 1
            p = charger_niveau(1)
            if p is not None:
                play_game(p, 1)
                input("Appuyez sur Entrée pour revenir au menu...")
        elif choice == "2":
            print("Sélection du niveau")
            # Vérifie que le numéro saisi est compris entre 1 et 40
            vtemp = False
            while not(vtemp): #Boucle tant que l'utilisateur n'a pas saisi un entier entre 1 et 40
                n = (input("Quel niveau voulez-vous : "))
                if n.isdigit():
                    if 0<int(n) and int(n)<=40:
                        vtemp = True
                        continue
                print("Utilise un entier stp entre 1 et 40")
            p = charger_niveau(int(n))
            if p is not None:
                play_game(p, int(n))
        elif choice == "3":
            # Affiche les règles et l'objectif du jeu
            print(r""" 
 /$$$$$$$                      /$$             /$$                                    
| $$__  $$                    | $$            | $$                                    
| $$  \ $$ /$$   /$$  /$$$$$$$| $$$$$$$       | $$$$$$$   /$$$$$$  /$$   /$$  /$$$$$$ 
| $$$$$$$/| $$  | $$ /$$_____/| $$__  $$      | $$__  $$ /$$__  $$| $$  | $$ /$$__  $$
| $$__  $$| $$  | $$|  $$$$$$ | $$  \ $$      | $$  \ $$| $$  \ $$| $$  | $$| $$  \__/
| $$  \ $$| $$  | $$ \____  $$| $$  | $$      | $$  | $$| $$  | $$| $$  | $$| $$      
| $$  | $$|  $$$$$$/ /$$$$$$$/| $$  | $$      | $$  | $$|  $$$$$$/|  $$$$$$/| $$      
|__/  |__/ \______/ |_______/ |__/  |__/      |__/  |__/ \______/  \______/ |__/      
\nBienvenue dans le jeu Rush Hour !
\nObjectif : Déplacer la voiture rouge (R) jusqu'à la sortie située à droite du plateau.""")
            input("Appuyez sur Entrée pour revenir au menu...")
        elif choice == "4":
            # Quitte complètement le programme
            print("Au revoir !")
            exit()
        else:
            print("Choix invalide.")


def charger_niveau(numero):
    """Charge le niveau spécifié et retourne un objet plateau.Plateau correspondant
    ENTRÉE -> numero : int
    SORTIE -> p : plateau.Plateau ou None si le niveau n'existe pas"""
    try:
        module = __import__( # Va chercher le fichier cartes.niveau_XX.py où XX est le numéro du niveau
            f"cartes.niveau_{numero:02d}",
            fromlist=["plateau"]
        )
        donnees_plateau = module.plateau
        p = plateau.Plateau(donnees_plateau) # Cree un objet plateau.Plateau à partir des données du niveau

        return p
    except ModuleNotFoundError: # renvoie None si le niveau n'existe pas
        print("Ce niveau n'existe pas.")
        return None


if __name__ == "__main__": #Vérifie que le fichier est lancé directement, pas importé depuis un autre fichier
    main()
