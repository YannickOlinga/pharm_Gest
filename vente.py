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

# Fonction pour rechercher un médicament
def rechercher_medicament():
    nom = entry_recherche.get()
    if not nom:
        messagebox.showerror("Erreur", "Veuillez entrer le nom du médicament")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "SELECT id, nom, prix, quantite FROM medicament WHERE nom LIKE %s"
        cursor.execute(query, (f"%{nom}%",))
        rows = cursor.fetchall()

        # Effacer les anciennes données du tableau
        for row in tree.get_children():
            tree.delete(row)

        # Ajouter les nouvelles données
        for row in rows:
            tree.insert("", "end", values=row)

        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de la recherche : {err}")

# Fonction pour enregistrer une vente
def enregistrer_vente():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Erreur", "Veuillez sélectionner un médicament")
        return

    medicament_id, nom, prix, quantite = tree.item(selected_item, "values")
    quantite_vendue = entry_quantite.get()

    if not quantite_vendue or not quantite_vendue.isdigit():
        messagebox.showerror("Erreur", "Veuillez entrer une quantité valide")
        return

    quantite_vendue = int(quantite_vendue)
    quantite_stock = int(quantite)

    if quantite_vendue > quantite_stock:
        messagebox.showerror("Erreur", "Quantité insuffisante en stock")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()

        # Mettre à jour la quantité en stock
        nouvelle_quantite = quantite_stock - quantite_vendue
        query = "UPDATE medicament SET quantite = %s WHERE id = %s"
        cursor.execute(query, (nouvelle_quantite, medicament_id))

        # Enregistrer la vente dans la table des vente
        query = "INSERT INTO vente (medicament_id, quantite_vendue, prix_total) VALUES (%s, %s, %s)"
        prix_total = quantite_vendue * float(prix)
        cursor.execute(query, (medicament_id, quantite_vendue, prix_total))

        conn.commit()
        messagebox.showinfo("Succès", "Vente enregistrée avec succès")
        rechercher_medicament()  # Rafraîchir la liste des médicaments
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement de la vente : {err}")

# Création de la fenêtre de vente
def ouvrir_vente():
    vente_window = tk.Tk()
    vente_window.title("Enregistrer une vente - Angel Pharma")
    vente_window.state('zoomed')  # Agrandir la fenêtre à la taille de l'écran
    vente_window.configure(bg="#001222")

    # Conteneur principal
    frame = tk.Frame(vente_window, bg="#001222")
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Titre
    label_titre = tk.Label(frame, text="Enregistrer une vente", font=("Arial", 24, "bold"), bg="#001222", fg="white")
    label_titre.pack(pady=20)

    # Recherche de médicaments
    recherche_frame = tk.Frame(frame, bg="#001222")
    recherche_frame.pack(fill="x", pady=10)

    label_recherche = tk.Label(recherche_frame, text="Rechercher un médicament:", font=("Arial", 12), bg="#001222", fg="white")
    label_recherche.pack(side="left", padx=10)

    global entry_recherche
    entry_recherche = tk.Entry(recherche_frame, font=("Arial", 12), width=30)
    entry_recherche.pack(side="left", padx=10)

    btn_rechercher = tk.Button(recherche_frame, text="Rechercher", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=rechercher_medicament)
    btn_rechercher.pack(side="left", padx=10)

    # Tableau pour afficher les médicaments
    global tree
    tree = ttk.Treeview(frame, columns=("ID", "Nom", "Prix", "Quantité"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Nom", text="Nom")
    tree.heading("Prix", text="Prix (FCFA)")
    tree.heading("Quantité", text="Quantité")
    tree.pack(fill="both", expand=True, pady=10)

    # Formulaire pour enregistrer une vente
    vente_frame = tk.Frame(frame, bg="#001222")
    vente_frame.pack(fill="x", pady=10)

    label_quantite = tk.Label(vente_frame, text="Quantité vendue:", font=("Arial", 12), bg="#001222", fg="white")
    label_quantite.pack(side="left", padx=10)

    global entry_quantite
    entry_quantite = tk.Entry(vente_frame, font=("Arial", 12), width=10)
    entry_quantite.pack(side="left", padx=10)

    btn_enregistrer = tk.Button(vente_frame, text="Enregistrer la vente", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=enregistrer_vente)
    btn_enregistrer.pack(side="left", padx=10)

    # Lancer la fenêtre
    vente_window.mainloop()

# Exemple d'appel pour ouvrir la page de vente
if __name__ == "__main__":
    ouvrir_vente()