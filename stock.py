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

# Fonction pour afficher les médicaments dans le tableau
def afficher_medicaments():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nom, prix, quantite FROM medicament")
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
        messagebox.showerror("Erreur", f"Erreur lors de la récupération des données : {err}")

# Fonction pour ajouter un médicament
def ajouter_medicament():
    nom = entry_nom.get()
    prix = entry_prix.get()
    quantite = entry_quantite.get()

    if not nom or not prix or not quantite:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "INSERT INTO medicament (nom, prix, quantite) VALUES (%s, %s, %s)"
        cursor.execute(query, (nom, prix, quantite))
        conn.commit()
        messagebox.showinfo("Succès", "Médicament ajouté avec succès")
        afficher_medicaments()  # Rafraîchir le tableau
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de l'ajout du médicament : {err}")

# Fonction pour supprimer un médicament
def supprimer_medicament():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Erreur", "Veuillez sélectionner un médicament")
        return

    medicament_id = tree.item(selected_item, "values")[0]
    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "DELETE FROM medicament WHERE id = %s"
        cursor.execute(query, (medicament_id,))
        conn.commit()
        messagebox.showinfo("Succès", "Médicament supprimé avec succès")
        afficher_medicaments()  # Rafraîchir le tableau
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Erreur", f"Erreur lors de la suppression du médicament : {err}")

# Création de la fenêtre de gestion de stock
def ouvrir_stock():
    stock_window = tk.Tk()
    stock_window.title("Gestion des stocks - Angel Pharma")
    stock_window.state('zoomed')  # Agrandir la fenêtre à la taille de l'écran
    stock_window.configure(bg="#001222")

    # Conteneur principal
    frame = tk.Frame(stock_window, bg="#001222")
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Titre
    label_titre = tk.Label(frame, text="Gestion des stocks de médicaments", font=("Arial", 24, "bold"), bg="#001222", fg="white")
    label_titre.pack(pady=20)

    # Tableau pour afficher les médicaments
    global tree
    tree = ttk.Treeview(frame, columns=("ID", "Nom", "Prix", "Quantité"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Nom", text="Nom")
    tree.heading("Prix", text="Prix (FCFA)")
    tree.heading("Quantité", text="Quantité")
    tree.pack(fill="both", expand=True, pady=10)

    # Boutons pour gérer les médicaments
    btn_frame = tk.Frame(frame, bg="#001222")
    btn_frame.pack(pady=10)

    btn_ajouter = tk.Button(btn_frame, text="Ajouter un médicament", font=("Arial", 12, "bold"), bg="#31db31", fg="white", padx=10, pady=5, command=ajouter_medicament)
    btn_ajouter.pack(side="left", padx=10)

    btn_supprimer = tk.Button(btn_frame, text="Supprimer un médicament", font=("Arial", 12, "bold"), bg="#ff4444", fg="white", padx=10, pady=5, command=supprimer_medicament)
    btn_supprimer.pack(side="left", padx=10)

    # Formulaire pour ajouter un médicament
    form_frame = tk.Frame(frame, bg="#001222")
    form_frame.pack(pady=20)

    label_nom = tk.Label(form_frame, text="Nom du médicament:", font=("Arial", 12), bg="#001222", fg="white")
    label_nom.grid(row=0, column=0, padx=10, pady=5)
    global entry_nom
    entry_nom = tk.Entry(form_frame, font=("Arial", 12))
    entry_nom.grid(row=0, column=1, padx=10, pady=5)

    label_prix = tk.Label(form_frame, text="Prix (FCFA):", font=("Arial", 12), bg="#001222", fg="white")
    label_prix.grid(row=1, column=0, padx=10, pady=5)
    global entry_prix
    entry_prix = tk.Entry(form_frame, font=("Arial", 12))
    entry_prix.grid(row=1, column=1, padx=10, pady=5)

    label_quantite = tk.Label(form_frame, text="Quantité:", font=("Arial", 12), bg="#001222", fg="white")
    label_quantite.grid(row=2, column=0, padx=10, pady=5)
    global entry_quantite
    entry_quantite = tk.Entry(form_frame, font=("Arial", 12))
    entry_quantite.grid(row=2, column=1, padx=10, pady=5)

    # Afficher les médicaments au démarrage
    afficher_medicaments()

    # Lancer la fenêtre
    stock_window.mainloop()

# Exemple d'appel pour ouvrir la page de gestion de stock
if __name__ == "__main__":
    ouvrir_stock()