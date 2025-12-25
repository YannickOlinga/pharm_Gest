import tkinter as tk
from tkinter import messagebox
import mysql.connector

import acceuil

# Fonction pour se connecter à la base de données
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="angel_pharma"
    )

# Fonction pour vérifier les identifiants du pharmacien
def verifier_connexion():
    email = entry_email.get()
    password = entry_password.get()

    if not email or not password:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "SELECT * FROM pharmacien WHERE email = %s AND password = %s"
        cursor.execute(query, (email, password))
        result = cursor.fetchone()

        if result:
            messagebox.showinfo("Succès", "Connexion réussie !")
            root.destroy()
            acceuil.ouvrir_accueil()  # Redirection vers l'accueil
        else:
            messagebox.showerror("Erreur", "Email ou mot de passe incorrect")

        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Problème de connexion à la base de données : {err}")

# Création de la fenêtre principale
root = tk.Tk()
root.title("Connexion Pharmacien")
root.geometry("400x500")
root.configure(bg="#001222")

# Conteneur principal
frame = tk.Frame(root, bg="#ffffff", padx=20, pady=20)
frame.pack(expand=True)

# Titre
label_title = tk.Label(frame, text="Connexion", font=("Arial", 24, "bold"), bg="#ffffff",fg="#001222")
label_title.pack(pady=10)

image = tk.PhotoImage(file="profile.png")

image_redimensionnee = image.subsample(6, 6)  # Divise la taille de l'image par 6

# Créer un label avec l'image redimensionnée
label_image = tk.Label(frame, image=image_redimensionnee)
label_image.pack(pady=20)

# Champ Email
label_email = tk.Label(frame, text="Email:", font=("Arial", 12), bg="#ffffff")
label_email.pack(anchor="w")
entry_email = tk.Entry(frame, font=("Arial", 12), width=30, bg="#c8c8c8")
entry_email.pack(pady=5)

# Champ Mot de passe
label_password = tk.Label(frame, text="Mot de passe:", font=("Arial", 12), bg="#ffffff")
label_password.pack(anchor="w")
entry_password = tk.Entry(frame, font=("Arial", 12), width=30, show="*", bg="#c8c8c8")
entry_password.pack(pady=5)

# Bouton de connexion
btn_connexion = tk.Button(frame, text="Se connecter", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=verifier_connexion)
btn_connexion.pack(pady=20)

# Lancer l'application
root.mainloop()
