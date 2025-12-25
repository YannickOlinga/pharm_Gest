import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import mysql.connector

# Connexion à la base de données
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="angel_pharma"
    )

# Fonction pour enregistrer une prescription
def enregistrer_prescription():
    nom_client = entry_nom_client.get()
    medicament = entry_medicament.get()
    quantite = entry_quantite.get()
    date_prescription = entry_date.get()

    if not nom_client or not medicament or not quantite or not date_prescription:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "INSERT INTO prescription (nomclient, medicament, quantite, dateprescription) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (nom_client, medicament, quantite, date_prescription))
        conn.commit()
        messagebox.showinfo("Succès", "Prescription enregistrée avec succès")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement de la prescription : {err}")

# Création de la fenêtre de prescription
def ouvrir_prescription():
    prescription_window = tk.Tk()
    prescription_window.title("Enregistrer une prescription - Angel Pharma")
    prescription_window.state('zoomed')  # Agrandir la fenêtre à la taille de l'écran
    prescription_window.configure(bg="#001222")

    # Conteneur principal
    frame = tk.Frame(prescription_window, bg="#001222")
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Titre
    label_titre = tk.Label(frame, text="Enregistrer une prescription", font=("Arial", 24, "bold"), bg="#001222", fg="white")
    label_titre.pack(pady=20)

    # Formulaire pour enregistrer une prescription
    form_frame = tk.Frame(frame, bg="#001222")
    form_frame.pack(pady=20)

    # Nom du client
    label_nom_client = tk.Label(form_frame, text="Nom du client:", font=("Arial", 12), bg="#001222", fg="white")
    label_nom_client.grid(row=0, column=0, padx=10, pady=5)
    global entry_nom_client
    entry_nom_client = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry_nom_client.grid(row=0, column=1, padx=10, pady=5)

    # Médicament
    label_medicament = tk.Label(form_frame, text="Médicament:", font=("Arial", 12), bg="#001222", fg="white")
    label_medicament.grid(row=1, column=0, padx=10, pady=5)
    global entry_medicament
    entry_medicament = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry_medicament.grid(row=1, column=1, padx=10, pady=5)

    # Quantité
    label_quantite = tk.Label(form_frame, text="Quantité:", font=("Arial", 12), bg="#001222", fg="white")
    label_quantite.grid(row=2, column=0, padx=10, pady=5)
    global entry_quantite
    entry_quantite = tk.Entry(form_frame, font=("Arial", 12), width=10)
    entry_quantite.grid(row=2, column=1, padx=10, pady=5)

    # Date de prescription
    label_date = tk.Label(form_frame, text="Date de prescription:", font=("Arial", 12), bg="#001222", fg="white")
    label_date.grid(row=3, column=0, padx=10, pady=5)
    global entry_date
    entry_date = tk.Entry(form_frame, font=("Arial", 12), width=20)
    entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))  # Date du jour par défaut
    entry_date.grid(row=3, column=1, padx=10, pady=5)

    # Bouton pour enregistrer la prescription
    btn_enregistrer = tk.Button(form_frame, text="Enregistrer", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=enregistrer_prescription)
    btn_enregistrer.grid(row=4, column=0, columnspan=2, pady=20)

    # Lancer la fenêtre
    prescription_window.mainloop()

# Exemple d'appel pour ouvrir la page de prescription
if __name__ == "__main__":
    ouvrir_prescription()