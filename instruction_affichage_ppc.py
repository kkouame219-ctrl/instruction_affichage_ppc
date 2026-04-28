import tkinter as tk
import random

def determiner_gagnant(joueur):
    ordi = random.choice(["pierre", "papier", "ciseaux"])
    choix_ordi.set(f"Ordi : {ordi}")
    
    if joueur == ordi:
        resultat = "Égalité !"
    elif (joueur == "pierre" and ordi == "ciseaux") or \
         (joueur == "papier" and ordi == "pierre") or \
         (joueur == "ciseaux" and ordi == "papier"):
        resultat = "Tu gagnes !"
        score_joueur.set(score_joueur.get() + 1)
    else:
        resultat = "L'ordi gagne !"
        score_ordi.set(score_ordi.get() + 1)
    
    Résultat.set(resultat)  # On met le résultat dans le champ d'entrée

def reset():
    score_joueur.set(0)
    score_ordi.set(0)
    Résultat.set("")
    choix_ordi.set("Ordi : ?")

def Exit():
    fenetre.destroy()

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Pierre Papier Ciseaux")
fenetre.geometry("300x350")

# Variables Tkinter
Résultat = tk.StringVar()  # ← Variable associée au champ d'entrée
score_joueur = tk.IntVar(value=0)
score_ordi = tk.IntVar(value=0)
choix_ordi = tk.StringVar(value="Ordi : ?")

# Titre
tk.Label(fenetre, text="PIERRE PAPIER CISEAUX", font=("Arial", 14, "bold")).pack(pady=10)

# Boutons de jeu
frame_boutons = tk.Frame(fenetre)
frame_boutons.pack(pady=10)
tk.Button(frame_boutons, text="Pierre", width=8, command=lambda: determiner_gagnant("pierre")).grid(row=0, column=0, padx=5)
tk.Button(frame_boutons, text="Papier", width=8, command=lambda: determiner_gagnant("papier")).grid(row=0, column=1, padx=5)
tk.Button(frame_boutons, text="Ciseaux", width=8, command=lambda: determiner_gagnant("ciseaux")).grid(row=0, column=2, padx=5)

# Affichage choix ordi
tk.Label(fenetre, textvariable=choix_ordi, font=("Arial", 12)).pack(pady=5)

# Champ d'entrée pour afficher le résultat ← Demandé dans la consigne
tk.Label(fenetre, text="Résultat :").pack()
tk.Entry(fenetre, textvariable=Résultat, state="readonly", justify="center", font=("Arial", 12, "bold"), width=20).pack(pady=5)

# Scores
tk.Label(fenetre, text="SCORES", font=("Arial", 12, "underline")).pack(pady=10)
tk.Label(fenetre, textvariable=tk.StringVar(value="Toi : "), font=("Arial", 11)).pack()
tk.Label(fenetre, textvariable=score_joueur, font=("Arial", 11)).pack()
tk.Label(fenetre, textvariable=tk.StringVar(value="Ordi : "), font=("Arial", 11)).pack()
tk.Label(fenetre, textvariable=score_ordi, font=("Arial", 11)).pack()

# Boutons Reset et Exit
frame_actions = tk.Frame(fenetre)
frame_actions.pack(pady=20)
tk.Button(frame_actions, text="Reset", width=8, command=reset).grid(row=0, column=0, padx=10)
tk.Button(frame_actions, text="Exit", width=8, command=Exit).grid(row=0, column=1, padx=10)

fenetre.mainloop()
import tkinter as tk
import random

def determiner_gagnant(joueur):
    ordi = random.choice(["pierre", "papier", "ciseaux"])
    choix_ordi.set(f"Ordi : {ordi}")
    
    if joueur == ordi:
        resultat = "Égalité !"
    elif (joueur == "pierre" and ordi == "ciseaux") or \
         (joueur == "papier" and ordi == "pierre") or \
         (joueur == "ciseaux" and ordi == "papier"):
        resultat = "Tu gagnes !"
        score_joueur.set(score_joueur.get() + 1)
    else:
        resultat = "L'ordi gagne !"
        score_ordi.set(score_ordi.get() + 1)
    
    Résultat.set(resultat)

def play():
    """Active les boutons de jeu quand on clique sur PLAY"""
    bouton_pierre.config(state="normal")
    bouton_papier.config(state="normal")
    bouton_ciseaux.config(state="normal")
    bouton_play.config(state="disabled")
    Résultat.set("Choisis : Pierre, Papier ou Ciseaux")

def reset():
    score_joueur.set(0)
    score_ordi.set(0)
    Résultat.set("")
    choix_ordi.set("Ordi : ?")
    # On désactive le jeu jusqu'à re-cliquer sur PLAY
    bouton_pierre.config(state="disabled")
    bouton_papier.config(state="disabled")
    bouton_ciseaux.config(state="disabled")
    bouton_play.config(state="normal")

def Exit():
    fenetre.destroy()

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Pierre Papier Ciseaux")
fenetre.geometry("300x400")

# Variables Tkinter
Résultat = tk.StringVar()
score_joueur = tk.IntVar(value=0)
score_ordi = tk.IntVar(value=0)
choix_ordi = tk.StringVar(value="Ordi : ?")

# Titre
tk.Label(fenetre, text="PIERRE PAPIER CISEAUX", font=("Arial", 14, "bold")).pack(pady=10)

# Bouton PLAY ← Demandé dans la consigne
bouton_play = tk.Button(fenetre, text="PLAY", width=15, height=2, bg="#4CAF50", fg="white", 
                        font=("Arial", 12, "bold"), command=play)
bouton_play.pack(pady=10)

# Boutons de jeu - désactivés au départ
frame_boutons = tk.Frame(fenetre)
frame_boutons.pack(pady=10)
bouton_pierre = tk.Button(frame_boutons, text="Pierre", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("pierre"))
bouton_pierre.grid(row=0, column=0, padx=5)
bouton_papier = tk.Button(frame_boutons, text="Papier", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("papier"))
bouton_papier.grid(row=0, column=1, padx=5)
bouton_ciseaux = tk.Button(frame_boutons, text="Ciseaux", width=8, state="disabled", 
                           command=lambda: determiner_gagnant("ciseaux"))
bouton_ciseaux.grid(row=0, column=2, padx=5)

# Affichage choix ordi
tk.Label(fenetre, textvariable=choix_ordi, font=("Arial", 12)).pack(pady=5)

# Champ d'entrée pour afficher le résultat
tk.Label(fenetre, text="Résultat :").pack()
tk.Entry(fenetre, textvariable=Résultat, state="readonly", justify="center", 
         font=("Arial", 12, "bold"), width=20).pack(pady=5)

# Scores
tk.Label(fenetre, text="SCORES", font=("Arial", 12, "underline")).pack(pady=10)
tk.Label(fenetre, text=f"Toi : {score_joueur.get()} - Ordi : {score_ordi.get()}", font=("Arial", 11)).pack()

# Boutons Reset et Exit
frame_actions = tk.Frame(fenetre)
frame_actions.pack(pady=20)
tk.Button(frame_actions, text="Reset", width=8, command=reset).grid(row=0, column=0, padx=10)
tk.Button(frame_actions, text="Exit", width=8, command=Exit).grid(row=0, column=1, padx=10)

fenetre.mainloop()
import tkinter as tk
import random

def determiner_gagnant(joueur):
    ordi = random.choice(["pierre", "papier", "ciseaux"])
    choix_ordi.set(f"Ordi : {ordi}")
    
    if joueur == ordi:
        resultat = "Égalité !"
    elif (joueur == "pierre" and ordi == "ciseaux") or \
         (joueur == "papier" and ordi == "pierre") or \
         (joueur == "ciseaux" and ordi == "papier"):
        resultat = "Tu gagnes !"
        score_joueur.set(score_joueur.get() + 1)
    else:
        resultat = "L'ordi gagne !"
        score_ordi.set(score_ordi.get() + 1)
    
    Résultat.set(resultat)
    label_scores.config(text=f"Toi : {score_joueur.get()} - Ordi : {score_ordi.get()}")

def play():
    """Active les boutons de jeu quand on clique sur PLAY"""
    bouton_pierre.config(state="normal")
    bouton_papier.config(state="normal")
    bouton_ciseaux.config(state="normal")
    bouton_play.config(state="disabled")
    Résultat.set("Choisis : Pierre, Papier ou Ciseaux")

def Reset():
    """Réinitialise le jeu : scores à 0 et désactive les boutons"""
    score_joueur.set(0)
    score_ordi.set(0)
    Résultat.set("Jeu réinitialisé. Clique sur PLAY")
    choix_ordi.set("Ordi : ?")
    label_scores.config(text="Toi : 0 - Ordi : 0")
    # On désactive le jeu jusqu'à re-cliquer sur PLAY
    bouton_pierre.config(state="disabled")
    bouton_papier.config(state="disabled")
    bouton_ciseaux.config(state="disabled")
    bouton_play.config(state="normal")

def Exit():
    fenetre.destroy()

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Pierre Papier Ciseaux")
fenetre.geometry("300x400")

# Variables Tkinter
Résultat = tk.StringVar()
score_joueur = tk.IntVar(value=0)
score_ordi = tk.IntVar(value=0)
choix_ordi = tk.StringVar(value="Ordi : ?")

# Titre
tk.Label(fenetre, text="PIERRE PAPIER CISEAUX", font=("Arial", 14, "bold")).pack(pady=10)

# Bouton PLAY
bouton_play = tk.Button(fenetre, text="PLAY", width=15, height=2, bg="#4CAF50", fg="white", 
                        font=("Arial", 12, "bold"), command=play)
bouton_play.pack(pady=10)

# Boutons de jeu - désactivés au départ
frame_boutons = tk.Frame(fenetre)
frame_boutons.pack(pady=10)
bouton_pierre = tk.Button(frame_boutons, text="Pierre", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("pierre"))
bouton_pierre.grid(row=0, column=0, padx=5)
bouton_papier = tk.Button(frame_boutons, text="Papier", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("papier"))
bouton_papier.grid(row=0, column=1, padx=5)
bouton_ciseaux = tk.Button(frame_boutons, text="Ciseaux", width=8, state="disabled", 
                           command=lambda: determiner_gagnant("ciseaux"))
bouton_ciseaux.grid(row=0, column=2, padx=5)

# Affichage choix ordi
tk.Label(fenetre, textvariable=choix_ordi, font=("Arial", 12)).pack(pady=5)

# Champ d'entrée pour afficher le résultat
tk.Label(fenetre, text="Résultat :").pack()
tk.Entry(fenetre, textvariable=Résultat, state="readonly", justify="center", 
         font=("Arial", 12, "bold"), width=25).pack(pady=5)

# Scores
tk.Label(fenetre, text="SCORES", font=("Arial", 12, "underline")).pack(pady=10)
label_scores = tk.Label(fenetre, text="Toi : 0 - Ordi : 0", font=("Arial", 11))
label_scores.pack()

# Boutons RESETER et Exit ← Bouton RESETER demandé
frame_actions = tk.Frame(fenetre)
frame_actions.pack(pady=20)
tk.Button(frame_actions, text="RESETER", width=8, command=Reset).grid(row=0, column=0, padx=10)
tk.Button(frame_actions, text="Exit", width=8, command=Exit).grid(row=0, column=1, padx=10)

fenetre.mainloop()
import tkinter as tk
import random

def determiner_gagnant(joueur):
    ordi = random.choice(["pierre", "papier", "ciseaux"])
    choix_ordi.set(f"Ordi : {ordi}")
    
    if joueur == ordi:
        resultat = "Égalité !"
    elif (joueur == "pierre" and ordi == "ciseaux") or \
         (joueur == "papier" and ordi == "pierre") or \
         (joueur == "ciseaux" and ordi == "papier"):
        resultat = "Tu gagnes !"
        score_joueur.set(score_joueur.get() + 1)
    else:
        resultat = "L'ordi gagne !"
        score_ordi.set(score_ordi.get() + 1)
    
    Résultat.set(resultat)
    label_scores.config(text=f"Toi : {score_joueur.get()} - Ordi : {score_ordi.get()}")

def play():
    """Active les boutons de jeu quand on clique sur PLAY"""
    bouton_pierre.config(state="normal")
    bouton_papier.config(state="normal")
    bouton_ciseaux.config(state="normal")
    bouton_play.config(state="disabled")
    Résultat.set("Choisis : Pierre, Papier ou Ciseaux")

def Reset():
    """Réinitialise le jeu : scores à 0 et désactive les boutons"""
    score_joueur.set(0)
    score_ordi.set(0)
    Résultat.set("Jeu réinitialisé. Clique sur PLAY")
    choix_ordi.set("Ordi : ?")
    label_scores.config(text="Toi : 0 - Ordi : 0")
    bouton_pierre.config(state="disabled")
    bouton_papier.config(state="disabled")
    bouton_ciseaux.config(state="disabled")
    bouton_play.config(state="normal")

def Sortie():
    """Ferme l'application"""
    fenetre.destroy()

# Fenêtre principale
fenetre = tk.Tk()
fenetre.title("Pierre Papier Ciseaux")
fenetre.geometry("300x400")

# Variables Tkinter
Résultat = tk.StringVar()  # Variable associée au champ d'entrée
score_joueur = tk.IntVar(value=0)
score_ordi = tk.IntVar(value=0)
choix_ordi = tk.StringVar(value="Ordi : ?")

# Titre
tk.Label(fenetre, text="PIERRE PAPIER CISEAUX", font=("Arial", 14, "bold")).pack(pady=10)

# Bouton PLAY
bouton_play = tk.Button(fenetre, text="PLAY", width=15, height=2, bg="#4CAF50", fg="white", 
                        font=("Arial", 12, "bold"), command=play)
bouton_play.pack(pady=10)

# Boutons de jeu - désactivés au départ
frame_boutons = tk.Frame(fenetre)
frame_boutons.pack(pady=10)
bouton_pierre = tk.Button(frame_boutons, text="Pierre", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("pierre"))
bouton_pierre.grid(row=0, column=0, padx=5)
bouton_papier = tk.Button(frame_boutons, text="Papier", width=8, state="disabled", 
                          command=lambda: determiner_gagnant("papier"))
bouton_papier.grid(row=0, column=1, padx=5)
bouton_ciseaux = tk.Button(frame_boutons, text="Ciseaux", width=8, state="disabled", 
                           command=lambda: determiner_gagnant("ciseaux"))
bouton_ciseaux.grid(row=0, column=2, padx=5)

# Affichage choix ordi
tk.Label(fenetre, textvariable=choix_ordi, font=("Arial", 12)).pack(pady=5)

# Champ d'entrée pour afficher le résultat
tk.Label(fenetre, text="Résultat :").pack()
tk.Entry(fenetre, textvariable=Résultat, state="readonly", justify="center", 
         font=("Arial", 12, "bold"), width=25).pack(pady=5)

# Scores
tk.Label(fenetre, text="SCORES", font=("Arial", 12, "underline")).pack(pady=10)
label_scores = tk.Label(fenetre, text="Toi : 0 - Ordi : 0", font=("Arial", 11))
label_scores.pack()

# Boutons RESETER et EXIT ← Bouton EXIT demandé
frame_actions = tk.Frame(fenetre)
frame_actions.pack(pady=20)
tk.Button(frame_actions, text="RESETER", width=8, command=Reset).grid(row=0, column=0, padx=10)
tk.Button(frame_actions, text="EXIT", width=8, command=Sortie).grid(row=0, column=1, padx=10)

fenetre.mainloop()