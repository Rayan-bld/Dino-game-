




# -*- coding: utf-8 -*-
"""
Created on Fri May 24 14:47:19 2024

@author: Rayan
"""

import tkinter as tk
import time  
import random
from PIL import Image, ImageTk

# Crée la fenêtre principale
fen = tk.Tk()
fen.title("Dinodash")

# Crée le canvas principal
cv = tk.Canvas(fen, width=1500, height=1000, background="#3498db")
cv.pack()

# Crée le sol et le ciel
cv.create_rectangle(0, 800, 1500, 1400, fill='#009432')

# Crée le dinosaure (vert)
dino = cv.create_rectangle(50, 770, 90, 810, fill="green")

# Liste des obstacles
obstacles = []

# Variables pour le saut du dinosaure
saut_en_cours = False
hauteur_saut = 250  # Augmente la hauteur du saut ici

# Score initial
score = 0
t0_obstacle = time.time()
# Crée le texte du score dans le coin supérieur droit
score_texte = cv.create_text(1450, 50, text=f"Score : {score}", fill="white", font=("Helvetica", 20), anchor="ne")

# Variable pour vérifier si le jeu est terminé
game_over = False

# Charge l'image du nuage
nuage_image = Image.open("nuage.png")
nuage_image = nuage_image.resize((290, 220), Image.ANTIALIAS)  # Redimensionne l'image pour augmenter sa taille
nuage_photo = ImageTk.PhotoImage(nuage_image)

# Liste des nuages
nuages = []

# Fonction pour déplacer les obstacles de droite à gauche
def deplacer_obstacle():
    for obstacle in obstacles:
        cv.move(obstacle, -15, 0)  # Déplace l'obstacle de 15 pixels vers la gauche

def creer_obstacle():
    global obstacles
    obstacle_type = random.choice([1, 2])
    if obstacle_type == 1:
        obstacles.append(cv.create_rectangle(1500, 750, 1540, 810, fill="#e55039"))  # Premier type d'obstacle
    else:
        obstacles.append(cv.create_rectangle(1500, 750, 1570, 810, fill="#f39c12"))  # Deuxième type d'obstacle

# Fonction pour faire sauter le dinosaure  
def sauter(event):
    global saut_en_cours, score
    if not saut_en_cours and not game_over:
        saut_en_cours = True
        for _ in range(10):
            cv.move(dino, 0, -hauteur_saut // 10)  # Déplace le dinosaure vers le haut
            fen.update()
            fen.after(20)  # Attend 20 ms entre chaque mouvement pour maintenir la vitesse initiale
        retablir_position()
        # Incrémente le score à chaque saut
        score += 1
        cv.itemconfig(score_texte, text=f"Score : {score}")  # Met à jour le texte du score

# Fonction pour rétablir la position du dinosaure
def retablir_position():
    global saut_en_cours
    for _ in range(10):  # Augmente le nombre d'itérations pour un retour plus lent
        cv.move(dino, 0, hauteur_saut // 10)  # Retourne à la position initiale
        fen.update()
        fen.after(20)  # Attend 20 ms entre chaque mouvement pour maintenir la vitesse initiale
    saut_en_cours = False

# Fonction de détection de collision
def collision():
    global obstacles, game_over
    for obstacle in obstacles:
        x1, y1, x2, y2 = cv.coords(dino)
        a1, b1, a2, b2 = cv.coords(obstacle)
        if x2 >= a1 and y2 >= b1 and not x1 >= a2:
            game_over = True
            print("Game over !")
            cv.create_text(750, 400, text="Game Over !", fill="red", font=("Helvetica", 40))
            cv.create_text(750, 450, text=f"Score : {score}", fill="white", font=("Helvetica", 30))
            return True
    return False

# Fonction pour créer un nuage
def creer_nuage():
    x = 1500
    y = random.randint(50, 300)  # Position Y aléatoire pour les nuages
    nuage = cv.create_image(x, y, image=nuage_photo)
    nuages.append(nuage)

# Fonction pour déplacer les nuages de droite à gauche
def deplacer_nuage():
    for nuage in nuages:
        cv.move(nuage, -5, 0)  # Déplace le nuage de 5 pixels vers la gauche

# Boucle principale du jeu
def game_loop():
    global t0_obstacle

    if not game_over:
        deplacer_obstacle()                    
        deplacer_nuage()

        if time.time() - t0_obstacle > random.uniform(2, 20):
            creer_obstacle()
            t0_obstacle = time.time()
        if time.time() % 5 < 0.02:  # Crée un nuage toutes les 5 secondes environ
            creer_nuage()
        if not collision():
            fen.after(20, game_loop)  # Réduit l'intervalle à 20 ms pour une animation plus fluide

# Fonction pour mettre à jour le score chaque seconde
def update_score():
    global score
    if not game_over:
        score += 1
        cv.itemconfig(score_texte, text=f"Score : {score}")
        fen.after(1000, update_score)  # Appelle cette fonction toutes les 1000 ms (1 seconde)

# Lie la touche espace à la fonction de saut
fen.bind("<space>", sauter)

# Démarre la boucle principale de la fenêtre
game_loop()
update_score()
fen.mainloop()





 

















