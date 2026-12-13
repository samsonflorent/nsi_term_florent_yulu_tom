import plateau

def demander_input(question):
    """Demande à l'utilisateur de saisir une réponse à une question, puis efface la ligne de saisie pour ne pas afficher la réponse à l'écran.
    ENTRÉE -> question : str
    SORTIE -> reponse : str"""
    print("\033[2K", end="")  # Efface la ligne actuelle
    reponse = input(question)
    print("\033[1A\033[2K", end="")  # Remonte et efface la ligne
    return reponse

def display_menu():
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
    """
    s = True
    coups = 0
    while s == True:
        print(f"\n{p}")
        userCarChoiceInput = demander_input("Quelle vehicule voulez vous sélectionner (v : voiture, c : camion) : ").lower()
        if userCarChoiceInput not in ["v", "c"]:
            print("Type de véhicule invalide.")
            continue
        userColorChoiceInput = demander_input("De quelle couleur est votre vehicule (Rouge : R, Bleu : B, Jaune : J, Orange : O, ... et ainsi de suite, ? : liste des caractères/couleurs ) : ").upper()
        if userColorChoiceInput == "?":
            print("R -> Rouge \nB->Bleu \nV->Vert \nJ->Jaune \nM->Magenta \nC->Cyan \nG->Gris \nO->Orange \nP->Rose")
            continue
        vehicule_selectionne = None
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
        print(vehicule_selectionne.afficher())

        direction = demander_input(
            "Dans quelle direction voulez-vous le déplacer "
            "(haut:H, bas:B, gauche:G, droite:D) ? "
        ).upper()

        directions = ["D","G","H","B"]
        
        if direction not in directions:
            print("Direction invalide.")
            continue
        nDistance = 0
        while nDistance == 0 :
            ReponseNDistance = demander_input("De combien de cases deplacer le véhicule : ")
            if ReponseNDistance.isdigit() and int(ReponseNDistance) > 0:
                nDistance = int(ReponseNDistance)
                continue
            else:
                print("Prenez un nombre plus grand que 0 svp")

        if p.mouvementdevoiture(vehicule_selectionne,direction,nDistance):
            print("Déplacement réussi !")
            coups += 1
            print(f"\nNombre de coups : {coups}")
            if userColorChoiceInput == "R" and userCarChoiceInput == "v":
                print(vehicule_selectionne.afficher())
                if p.sortie(vehicule_selectionne):
                    print(r"""                             .''.       
                               .''.      .        *''*    :_\/_:     . 
                              :_\/_:   _\(/_  .:.*_\/_*   : /\ :  .'.:.'.
                          .''.: /\ :   ./)\   ':'* /\ * :  '..'.  -=:o:=-
                         :_\/_:'.:::.    ' *''*    * '.\./.' _\(/_'.':'.'
                         : /\ : :::::     *_\/_*     -= o =-  /)\    '  *
                          '..'  ':::'     * /\ *     .'/.\.'.   '
                                           *..*         :
                               
                                
                        """)
                    print(f"Bravo tu as gagné le niveau {numero} en {coups+1} coups !")
                    reponseNextLevel = input("Voulez vous passer au niveau suivant ? (o/n) : ").lower()
                    s = False
                    if reponseNextLevel == "o":
                        if numero == 40:
                            print("Félicitations ! Vous avez terminé tous les niveaux disponibles.")
                            break
                        p = charger_niveau(numero+1)
                        play_game(p, numero+1)                 
        else:
            print("Déplacement impossible !")
        
def main():
    """fonction principale du jeu"""
    while True:
        display_menu()
        choice = input("Votre choix : ")
        if choice == "1":
            p = charger_niveau(1)
            if p is not None:
                play_game(p, 1)
                input("Appuyez sur Entrée pour revenir au menu...")
        elif choice == "2":
            print("Sélection du niveau")
            vtemp = False
            while not(vtemp):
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
            print("Au revoir !")
            exit()
        else:
            print("Choix invalide.")


def charger_niveau(numero):
    """Charge le niveau spécifié et retourne un objet plateau.Plateau correspondant
    ENTRÉE -> numero : int
    SORTIE -> p : plateau.Plateau ou None si le niveau n'existe pas"""
    try:
        module = __import__(
            f"cartes.niveau_{numero:02d}",
            fromlist=["plateau"]
        )
        donnees_plateau = module.plateau
        p = plateau.Plateau(donnees_plateau)

        return p
    except ModuleNotFoundError:
        print("Ce niveau n'existe pas.")
        return None


if __name__ == "__main__":
    main()