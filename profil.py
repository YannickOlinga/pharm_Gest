import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Connexion à la base de données
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="angel_pharma"
    )

# Fonction pour charger les informations du profil
def charger_profil():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "SELECT nom, email, telephone FROM pharmacien WHERE id = %s"
        cursor.execute(query, (1,))  # Remplacez 1 par l'ID de l'utilisateur connecté
        result = cursor.fetchone()

        if result:
            entry_nom.delete(0, tk.END)
            entry_nom.insert(0, result[0])
            entry_email.delete(0, tk.END)
            entry_email.insert(0, result[1])
            entry_telephone.delete(0, tk.END)
            entry_telephone.insert(0, result[2])

        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors du chargement du profil : {err}")

# Fonction pour mettre à jour les informations du profil
def mettre_a_jour_profil():
    nom = entry_nom.get()
    email = entry_email.get()
    telephone = entry_telephone.get()

    if not nom or not email or not telephone:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "UPDATE pharmacien SET nom = %s, email = %s, telephone = %s WHERE id = %s"
        cursor.execute(query, (nom, email, telephone, 1))  # Remplacez 1 par l'ID de l'utilisateur connecté
        conn.commit()
        messagebox.showinfo("Succès", "Profil mis à jour avec succès")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de la mise à jour du profil : {err}")

# Création de la fenêtre de profil
def ouvrir_profil():
    profil_window = tk.Tk()
    profil_window.title("Profil - Angel Pharma")
    profil_window.state('zoomed')  # Agrandir la fenêtre à la taille de l'écran
    profil_window.configure(bg="#001222")

    # Conteneur principal
    frame = tk.Frame(profil_window, bg="#001222")
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Titre
    label_titre = tk.Label(frame, text="Profil", font=("Arial", 24, "bold"), bg="#001222", fg="white")
    label_titre.pack(pady=20)

    # Formulaire pour les informations du profil
    form_frame = tk.Frame(frame, bg="#001222")
    form_frame.pack(pady=20)

    # Nom
    label_nom = tk.Label(form_frame, text="Nom:", font=("Arial", 12), bg="#001222", fg="white")
    label_nom.grid(row=0, column=0, padx=10, pady=5)
    global entry_nom
    entry_nom = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry_nom.grid(row=0, column=1, padx=10, pady=5)

    # Email
    label_email = tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="#001222", fg="white")
    label_email.grid(row=1, column=0, padx=10, pady=5)
    global entry_email
    entry_email = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry_email.grid(row=1, column=1, padx=10, pady=5)

    # Téléphone
    label_telephone = tk.Label(form_frame, text="Téléphone:", font=("Arial", 12), bg="#001222", fg="white")
    label_telephone.grid(row=2, column=0, padx=10, pady=5)
    global entry_telephone
    entry_telephone = tk.Entry(form_frame, font=("Arial", 12), width=20)
    entry_telephone.grid(row=2, column=1, padx=10, pady=5)

    # Bouton pour mettre à jour le profil
    btn_mettre_a_jour = tk.Button(form_frame, text="Mettre à jour", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=mettre_a_jour_profil)
    btn_mettre_a_jour.grid(row=3, column=0, columnspan=2, pady=20)

    # Charger les informations du profil au démarrage
    charger_profil()

    # Lancer la fenêtre
    profil_window.mainloop()

# Exemple d'appel pour ouvrir la page de profil
if __name__ == "__main__":
    ouvrir_profil()