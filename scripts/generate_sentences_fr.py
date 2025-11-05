# scripts/generate_sentences_fr.py
import os

sentences = [
    "L'intelligence artificielle transforme la recherche scientifique dans de nombreux domaines.",
    "Le changement climatique représente un défi majeur pour les écosystèmes côtiers.",
    "Les modèles d'apprentissage automatique nécessitent de grandes quantités de données de qualité.",
    "La Commission européenne promeut le développement durable à travers des initiatives de recherche.",
    "Les réseaux neuronaux profonds atteignent une précision remarquable pour la reconnaissance d'images.",
    "Les sources d'énergie renouvelable sont essentielles pour réduire les émissions de gaz à effet de serre.",
    "Le traitement automatique du langage permet aux ordinateurs de comprendre la langue humaine.",
    "La protection des données personnelles devient cruciale à l'ère du numérique.",
    "Les logiciels open source favorisent la collaboration entre scientifiques et développeurs.",
    "Les technologies de séquençage génomique ont révolutionné la biologie moderne.",
    "Les courants océaniques jouent un rôle clé dans la régulation du climat mondial.",
    "Les réseaux de neurones apprennent à reconnaître des motifs complexes à partir de données brutes.",
    "La pandémie de COVID-19 a accéléré l'adoption des technologies numériques.",
    "Les investissements dans les énergies renouvelables continuent de croître dans l'Union européenne.",
    "La recherche en robotique vise à améliorer la sécurité et l'efficacité au travail.",
    "L'informatique quantique pourrait transformer la sécurité des données et le chiffrement.",
    "L'agriculture durable soutient à la fois la croissance économique et la santé de l'environnement.",
    "Le système solaire se compose de huit planètes en orbite autour du soleil.",
    "La traduction automatique s'est considérablement améliorée grâce aux architectures Transformers.",
    "Les satellites d'observation recueillent des données sur la surface et l'atmosphère de la Terre.",
]

# Create variations to reach 500 sentences
output = []
for i in range(25):
    for s in sentences:
        output.append(f"{s} ({i+1})")

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/sentences_fr.txt", "w") as f:
    f.write("\n".join(output))

print("✅ Created data/raw/sentences_fr.txt with 500 French sentences.")
