from main import play_game, charger_niveau
import tkinter as tk

# Création de la fenêtre principale du jeu
fenetre = tk.Tk()
fenetre.title("Rush Hour")
fenetre.geometry("800x800")
fenetre.config(background="#202B3C")

# Création du titre principal du jeu
titre = tk.Label(
    fenetre,
    text="🚘 RUSH HOUR",
    font=("Arial", 34, "bold"),
    bg="#202B3C",
    fg="white"
)
titre.place(relx=0.5, y=100, anchor="center")# Positionnement du titre au centre de la fenêtre

# Création du sous-titre du jeu
label = tk.Label(
    fenetre,
    text="Le défi ultime des embouteillages !",
    font=("Arial", 15, "italic"),
    bg="#202B3C",
    fg="#FFD166"
)
# Positionnement du sous-titre
label.place(relx=0.5, y=155, anchor="center")


def bouton_jouer():
     """Affiche un message dans la console lorsque le joueur clique sur Jouer.
    ENTRÉE -> 
    SORTIE -> 
    """
     # Affichage d'un message dans la console
    print("Jouer")

def bouton_niveau():
     """Ouvre une nouvelle fenêtre permettant de choisir un niveau.
    ENTRÉE -> 
    SORTIE -> 
    """
    # Création d'une nouvelle fenêtre secondaire
    nouvelle_fenetre = tk.Toplevel(fenetre)
    nouvelle_fenetre.title("Choisir un niveau")
    nouvelle_fenetre.geometry("600x600")
    nouvelle_fenetre.config(bg="#202B3C")

    # Création du titre de la fenêtre des niveaux
    titre = tk.Label(
        nouvelle_fenetre,
        text="CHOISIS TON NIVEAU",
        font=("Arial", 24, "bold"),
        bg="#202B3C",
        fg="white"
    )
    titre.pack(pady=20) # Affichage du titre avec une marge verticale

    cadre = tk.Frame(nouvelle_fenetre, bg="#202B3C")# Création d'un cadre pour contenir les boutons des niveaux
    cadre.pack(pady=10) # Affichage du cadre

    def choisir(n):
        """Charge le niveau choisi et lance la partie.
        ENTRÉE -> n : numéro du niveau choisi
        SORTIE -> 
        """

        # Chargement des données du niveau sélectionné
        p = charger_niveau(n)

         # Vérification que le niveau existe et a bien été chargé
        if p is not None:
            nouvelle_fenetre.destroy()
            play_game(p) # Lancement du jeu avec le plateau chargé

        # Boucle bornée pour créer les 40 boutons de niveaux    
        for i in range(1, 41): 

        bouton = tk.Button(
            cadre,
            text=str(i),
            font=("Arial", 14, "bold"),
            bg="#FFD166",
            fg="black",
            width=7,
            height=2,
            command=lambda n=i: choisir(n)
        ) # Association du bouton à la fonction choisir
            # lambda permet de mémoriser le numéro du niveau

         # Positionnement du bouton dans une grille de 5 colonnes
        bouton.grid(
            row=(i-1)//5,
            column=(i-1)%5,
            padx=6,
            pady=6
        )



def bouton_quitter():
    """Ferme la fenêtre principale du jeu.
    ENTRÉE -> 
    SORTIE -> 
    """
     # Fermeture de la fenêtre principale
    fenetre.destroy()

# Création du bouton Jouer
bouton = tk.Button(
    fenetre,
    text="▶ JOUER",
    command=lambda: play_game(charger_niveau(1)),# Chargement du niveau 1 puis lancement de la partie
    bg="#FFD166",
    fg="black",
    font=("Arial", 12, "bold"),
    width=20
)
bouton.place(x=300, y=300)

# Création du bouton permettant de choisir un niveau
niveau = tk.Button(
    fenetre,
    text="⚙ NIVEAU",
    command=bouton_niveau,
    bg="#FFD166",
    fg="black",
    font=("Arial", 12, "bold"),
    width=20
)
niveau.place(x=300, y=400)

# Création du bouton permettant de quitter le jeu
quitter = tk.Button(
    fenetre,
    text="✖ QUITTER",
    command=bouton_quitter,
    bg="#FFD166",
    fg="black",
    font=("Arial", 12, "bold"),
    width=20
)
quitter.place(x=300, y=500)

# Boucle principale qui maintient la fenêtre ouverte
# et attend les actions de l'utilisateur
fenetre.mainloop()
