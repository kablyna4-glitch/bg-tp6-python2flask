from flask import Flask, render_template, request, redirect
import json  # Cours Slide 33 : importation du module json

# Cours Slide 99 : Instanciation de l'application Flask
app = Flask(__name__)

# Cours Slide 32 & TP6 Slide 6 : Liste de dictionnaires "persons"
# Chaque dictionnaire possède les attributs : nom, prenom, points
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
]

# Route '/' : Affichage initial du tableau (TP6 Slide 6)
# Cours Slide 105-113 : Décorateur @app.route et render_template

@app.route('/')
def index():
    # Cours Slide 38 & 41 : Calcul dynamique du nombre de lignes et total des points
    lignes = len(persons)
    total_points = sum(p["points"] for p in persons)
    # Cours Slide 139-140 : Envoi des données au template index.html
    return render_template('index.html', data=persons, lignes=lignes, total_points=total_points)

# Route '/formAdd' : Affiche le formulaire d'ajout (TP6 Slide 7)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# Route '/addPerson' : Ajoute une personne dans la liste persons (TP6 Slide 7)
# Cours Slide 131-132 : Méthode POST et récupération via request.form

@app.route('/addPerson', methods=['POST'])
def addPerson():
    # Récupération des champs du formulaire (name="nom", "prenom", "points")
    nom = request.form['nom']
    prenom = request.form['prenom']
    points = int(request.form['points'])

    # Cours Slide 27 : Méthode append() pour ajouter un dictionnaire à la liste
    persons.append({"nom": nom, "prenom": prenom, "points": points})

    # Redirection vers la page d'accueil '/' (TP6 Slide 7)
    return redirect('/')
# Route '/formDelete' : Affiche le formulaire de suppression (TP6 Slide 8)

@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')
# Route '/deletePerson' : Supprime une personne par son numéro (id) (TP6 Slide 8)
# Cours Slide 35 (condition if) & Slide 27 (méthode pop)

@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    # Récupère toutes les cases cochées du tableau (TP4 Étape 7 + Flask request.form)
    ids = request.form.getlist('id')

    # Convertit les numéros affichés en indices, puis trie à l’envers avant pop()
    indices = sorted((int(person_id) - 1 for person_id in ids), reverse=True)

    for idx in indices:
        # Vérifie que l’indice existe avant de supprimer l’objet
        if 0 <= idx < len(persons):
            persons.pop(idx)

    # Redirection vers la page d’accueil
    return redirect('/')
# Route '/dataJson' : Affiche le JSON des 3 variables (TP6 Slide 9)
# Cours Slide 33 : Encodage en JSON avec json.dumps()

@app.route('/dataJson')
def dataJson():
    lignes = len(persons)
    total_points = sum(p["points"] for p in persons)

    # TP6 Slide 9 : Objet JSON encodant data (persons), lignes et points
    payload = {
        "data": persons,
        "lignes": lignes,
        "points": total_points
    }
    json_str = json.dumps(payload, ensure_ascii=False)
    # Cours Slide 16 & TP6 Slide 9 : Affichage dans la console serveur
    print(json_str)

    return render_template('dataJson.html', json_data=json_str)


# Cours Slide 56 & 99 : Point d'entrée du programme, port 5002 pour éviter conflit avec 5000/5001
if __name__ == '__main__':
    app.run(debug=True, port=5002)
