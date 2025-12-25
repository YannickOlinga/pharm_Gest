import tkinter as tk
from tkinter import ttk

import profil
import stock
import prescription
import vente

def ouvrir_accueil():
    # Création de la fenêtre d'accueil
    accueil_window = tk.Tk()
    accueil_window.title("Angel Pharma")
    accueil_window.state('zoomed')  # Agrandir la fenêtre à la taille de l'écran
    accueil_window.configure(bg="#001222")

    # Conteneur principal (diviser la fenêtre en deux parties : gauche et droite)
    frame_gauche = tk.Frame(accueil_window, bg="#31db31")  # Fond vert pour les boutons
    frame_gauche.pack(side="left", fill="both", expand=False)

    frame_droite = tk.Frame(accueil_window, bg="#001222")  # Fond bleu foncé pour l'image
    frame_droite.pack(side="right", fill="both", expand=True)

    # Boutons des fonctionnalités à gauche
    btn_style = {"font": ("Arial", 14, "bold"), "bg": "#001222", "fg": "white", "bd": 0, "padx": 20, "pady": 10, "width": 20}

    # Image à gauche : le logo de GESPHARMA
    try:
        image = tk.PhotoImage(file="logo.png")  # Chargez votre image ici
        image = image.subsample(4, 4)  # Redimensionner l'image si nécessaire
        label_image = tk.Label(frame_gauche, image=image)
        label_image.image = image  # Garder une référence pour éviter la suppression par le garbage collector
        label_image.pack(pady=50, padx=50)
    except Exception as e:
        print(f"Erreur lors du chargement de l'image : {e}")
        label_erreur = tk.Label(frame_droite, text="Image non trouvée", font=("Arial", 14), bg="#001222", fg="white")
        label_erreur.pack(pady=50, padx=50)

    # Fonctions de redirection
    def ouvrir_vente():
        print("Redirection vers la page ENREGISTRER VENTE")
        vente.ouvrir_vente()

    def ouvrir_prescription():
        print("Redirection vers la page PRESCRIPTION")
        prescription.ouvrir_prescription()

    def ouvrir_stock():
        print("Redirection vers la page STOCK MEDICAMENT")
        stock.ouvrir_stock()

    def ouvrir_profil():
        print("Redirection vers la page PROFIL")
        profil.ouvrir_profil()

    # Boutons avec redirection
    btn_home = tk.Button(frame_gauche, text="HOME", **btn_style)
    btn_home.pack(pady=10)

    btn_vente = tk.Button(frame_gauche, text="ENREGISTRER VENTE", **btn_style, command=ouvrir_vente)
    btn_vente.pack(pady=10)

    btn_prescription = tk.Button(frame_gauche, text="PRESCRIPTION", **btn_style, command=ouvrir_prescription)
    btn_prescription.pack(pady=10)

    btn_stock = tk.Button(frame_gauche, text="STOCK MEDICAMENT", **btn_style, command=ouvrir_stock)
    btn_stock.pack(pady=10)

    btn_profil = tk.Button(frame_gauche, text="PROFIL", **btn_style, command=ouvrir_profil)
    btn_profil.pack(pady=10)

    # Texte de bienvenue à droite
    label_bienvenue = tk.Label(
        frame_droite,
        text="BIENVENUE DANS L'APPLICATION DE GESPHARMA",
        font=("Arial", 20, "bold"),
        bg="#31db31",
        fg="white"
    )
    label_bienvenue.pack(pady=40, padx=20)

    # Texte d'accueil à droite
    label_bienvenue2 = tk.Label(
        frame_droite,
        text="Chère pharmacienne, cher pharmacien, nous sommes ravis de vous accompagner dans la gestion de votre pharmacie au quotidien.",
        font=("Arial", 16),
        bg="#001222",
        fg="#888888"
    )
    label_bienvenue2.pack(pady=40, padx=20)

    # Image à droite (remplacer "photo_acceuil.png" par le chemin de votre image)
    try:
        image = tk.PhotoImage(file="photo_acceuil.png")  # Chargez votre image ici
        image = image.subsample(1, 1)  # Redimensionner l'image si nécessaire
        label_image = tk.Label(frame_droite, image=image, bg="#001222")
        label_image.image = image  # Garder une référence pour éviter la suppression par le garbage collector
        label_image.pack(pady=50, padx=50)
    except Exception as e:
        print(f"Erreur lors du chargement de l'image : {e}")
        label_erreur = tk.Label(frame_droite, text="Image non trouvée", font=("Arial", 14), bg="#001222", fg="white")
        label_erreur.pack(pady=50, padx=50)

    # Lancer la fenêtre d'accueil
    accueil_window.mainloop()

# Exemple d'appel pour ouvrir la page d'accueil
if __name__ == "__main__":
    ouvrir_accueil()