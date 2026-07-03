import json
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

code_a_analyser = """
def calculer_moyenne(notes):
    total = 0
    for note in notes:
        total += note
    return total / len(notes)
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": """Tu es une experte Python.
            Tu réponds UNIQUEMENT en JSON valide.
            Aucun texte avant ou après le JSON.
            Aucun ```json ou ```.
            Juste le JSON brut."""
        },
        {
            "role": "user",
            "content": f"""
            Analyse ce code et réponds avec ce format JSON exactement :
            {{
            "a_un_bug": true ou false,
            "nombre_de_bugs": nombre,
            "bugs": [
                {{
                "ligne": numéro de ligne,
                "type": "type d'erreur",
                "description": "explication courte",
                "correction": "code corrigé"
                }}
            ],
            "qualite_code": "bon / moyen / mauvais",
            "conseil": "un conseil pro"
            }}

            Code à analyser :
            {code_a_analyser}
            """
        }
    ]
)

# On récupère le texte brut
texte_brut = response.choices[0].message.content

# On convertit en vrai objet Python
resultat = json.loads(texte_brut)

# Maintenant on peut naviguer dans la réponse comme un dict !
print("A un bug ?", resultat["a_un_bug"])
print("Nombre de bugs :", resultat["nombre_de_bugs"])
print("Qualité du code :", resultat["qualite_code"])
print("Conseil :", resultat["conseil"])
print("\nDétail des bugs :")
for bug in resultat["bugs"]:
    print(f"  - Ligne {bug['ligne']} : {bug['type']} → {bug['description']}")