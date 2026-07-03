import os
import json
import requests
from groq import Groq
from dotenv import load_dotenv

# Charge les variables du fichier .env (ta clé API)
load_dotenv()

# Connexion au LLM via l'API Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# ============================================================
# PARTIE 2 — LES OUTILS (vraies fonctions Python)
# Ce sont les actions que l'agent peut vraiment exécuter.
# Le LLM décide LEQUEL utiliser, mais c'est TON code qui agit.
# ============================================================

def calculatrice(expression: str) -> str:
    """
    Calcule une expression mathématique.
    - expression : string, ex: "128 * 47"
    - eval()     : fonction Python qui exécute une expression mathématique
    - try/except : si l'expression est invalide, on retourne un message d'erreur
                   propre au lieu de faire crasher le programme
    """
    try:
        resultat = eval(expression)
        return f"Le résultat de {expression} est {resultat}"
    except:
        return "Expression invalide"


def get_meteo(ville: str) -> str:
    """
    Récupère la météo actuelle d'une ville.
    - ville    : string, ex: "Paris"
    - wttr.in  : API météo gratuite, pas besoin de clé API
    - format=3 : réponse courte sur une ligne
    - lang=fr  : réponse en français
    """
    url = f"https://wttr.in/{ville}?format=3&lang=fr"
    response = requests.get(url)
    return response.text


def assistant_git(question: str) -> str:
    """
    Répond aux questions Git depuis une base de connaissance.
    - Version simplifiée du RAG (recherche par mot-clé au lieu d'embeddings)
    - On cherche les documents qui contiennent au moins un mot de la question
    - On retourne les 2 documents les plus pertinents
    """
    # Notre base de connaissance Git
    documents = [
        "Pour créer un nouveau dépôt Git, utilise la commande 'git init' dans ton dossier de projet.",
        "Pour ajouter des fichiers modifiés à la zone de staging, utilise 'git add .' pour tout ajouter, ou 'git add nom_fichier' pour un fichier précis.",
        "Pour valider tes modifications avec un message, utilise 'git commit -m \"ton message\"'.",
        "Pour envoyer tes commits vers le dépôt distant, utilise 'git push origin nom_de_branche'.",
        "Pour créer une nouvelle branche, utilise 'git checkout -b nom_de_branche'.",
        "Pour annuler le dernier commit sans perdre les modifications, utilise 'git reset --soft HEAD~1'.",
    ]

    # On met la question en minuscules pour comparer sans tenir compte des majuscules
    question_lower = question.lower()

    # Pour chaque document, on vérifie si AU MOINS UN mot de la question
    # apparaît dans le document
    resultats = [doc for doc in documents if any(
        mot in doc.lower() for mot in question_lower.split()
    )]

    # On retourne les 2 premiers résultats, ou un message si rien trouvé
    if resultats:
        return "\n".join(resultats[:2])
    return "Information non trouvée dans la base Git."


# ============================================================
# PARTIE 3 — DESCRIPTION DES OUTILS POUR LE LLM
# Le LLM ne peut pas voir ton code Python.
# On lui écrit une "notice" pour chaque outil en JSON.
# C'est en lisant ces descriptions qu'il décide quel outil utiliser.
# ============================================================

outils = [
    {
        "type": "function",         # toujours "function" pour un outil Python
        "function": {
            # nom EXACT de la fonction Python — doit correspondre exactement
            "name": "calculatrice",

            # ⭐ CHAMP LE PLUS IMPORTANT — le LLM lit ça pour décider
            # si cette description est floue → le LLM choisit le mauvais outil
            "description": "Calcule une expression mathématique. Utilise cet outil pour tout calcul numérique.",

            # Les paramètres que la fonction attend
            "parameters": {
                "type": "object",
                "properties": {
                    # Nom du paramètre → doit correspondre au paramètre de la fonction Python
                    "expression": {
                        "type": "string",
                        "description": "L'expression mathématique à calculer, ex: '128 * 47'"
                    }
                },
                # Paramètres obligatoires
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_meteo",
            "description": "Utilise cet outil pour obtenir la météo actuelle d'une ville. Fournis uniquement le nom de la ville en paramètre.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ville": {
                        "type": "string",
                        "description": "Le nom de la ville, ex: 'Paris'"
                    }
                },
                "required": ["ville"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "assistant_git",
            "description": "Répond aux questions sur les commandes Git et les procédures de déploiement.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "La question sur Git"
                    }
                },
                "required": ["question"]
            }
        }
    }
]


# ============================================================
# PARTIE 4 — CORRESPONDANCE nom (string) → fonction Python
# Le LLM retourne le NOM de l'outil sous forme de string.
# Ce dictionnaire fait le lien avec la vraie fonction Python.
#
# Exemple :
# nom_outil = "calculatrice"              ← string du LLM
# fonction = fonctions_disponibles[nom_outil]  ← vraie fonction Python
# fonction(expression="128 * 47")         ← on l'exécute !
# ============================================================

fonctions_disponibles = {
    "calculatrice": calculatrice,
    "get_meteo": get_meteo,
    "assistant_git": assistant_git,
}


# ============================================================
# PARTIE 5 — LA BOUCLE AGENT (le cœur !)
# C'est ici que tout se connecte :
# 1. On envoie la question + les outils au LLM
# 2. Le LLM décide quel outil utiliser
# 3. TON code exécute vraiment l'outil
# 4. On renvoie le résultat au LLM
# 5. Le LLM formule la réponse finale
# ============================================================

def agent(question):
    print(f"\n{'='*50}")
    print(f"Question : {question}")
    print(f"{'='*50}")

    # On prépare l'historique de conversation
    # Même principe que notre chatbot — system + user
    historique = [
        {
            "role": "system",
            "content": "Tu es un assistant intelligent. Tu réponds en français. Tu utilises les outils disponibles quand c'est nécessaire."
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # --- ÉTAPE 1 : on envoie la question + les outils au LLM ---
    # tools=outils → nouveauté par rapport au chatbot simple !
    # Le LLM reçoit la liste des outils disponibles et leurs descriptions
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=historique,
        tools=outils,
    )

    message = response.choices[0].message

    # --- ÉTAPE 2 : le LLM veut-il utiliser un outil ? ---
    # Si oui → message.tool_calls contient sa décision
    # Si non → message.content contient sa réponse directe
    if message.tool_calls:

        # On récupère l'outil choisi par le LLM
        outil_choisi = message.tool_calls[0]

        # Le nom de l'outil (string) → ex: "calculatrice"
        nom_outil = outil_choisi.function.name

        # Les paramètres choisis par le LLM (string JSON → dict Python)
        # json.loads() convertit '{"expression": "128 * 47"}' en {"expression": "128 * 47"}
        parametres = json.loads(outil_choisi.function.arguments)

        print(f"🔧 Outil choisi : {nom_outil}")
        print(f"📥 Paramètres  : {parametres}")

        # --- ÉTAPE 3 : TON code exécute vraiment l'outil ---
        # On récupère la vraie fonction Python via le dictionnaire
        fonction = fonctions_disponibles[nom_outil]

        # ** déballage de dictionnaire :
        # fonction(**{"expression": "128 * 47"})
        # est équivalent à :
        # fonction(expression="128 * 47")
        resultat = fonction(**parametres)

        print(f"📤 Résultat    : {resultat}")

        # --- ÉTAPE 4 : on renvoie le résultat au LLM ---
        # On ajoute la décision du LLM à l'historique
        historique.append(message)

        # On ajoute le résultat de l'outil avec le rôle "tool"
        # tool_call_id : lie ce résultat à la décision du LLM
        historique.append({
            "role": "tool",
            "tool_call_id": outil_choisi.id,
            "content": resultat
        })

        # L'historique ressemble maintenant à :
        # system    → "Tu es un assistant..."
        # user      → "Combien fait 128 * 47 ?"
        # assistant → décision : "j'utilise calculatrice(128 * 47)"
        # tool      → résultat : "Le résultat est 6016"

        # --- ÉTAPE 5 : le LLM formule la réponse finale ---
        # Il voit la question + le résultat de l'outil
        # et formule une réponse naturelle en français
        response_finale = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=historique,
        )
        print(f"\n✅ Réponse : {response_finale.choices[0].message.content}")

    else:
        # Pas besoin d'outil → le LLM répond directement
        # Ex: "C'est quoi la capitale de France ?" → pas besoin d'outil
        print(f"\n✅ Réponse directe (sans outil) : {message.content}")


# ============================================================
# TESTS — 4 questions pour voir l'agent en action
# ============================================================

# Test 1 : doit utiliser la calculatrice
agent("Combien fait 128 multiplié par 47 ?")

# Test 2 : doit utiliser get_meteo
agent("Quel temps fait-il à Paris ?")

# Test 3 : doit utiliser assistant_git
agent("Comment je crée une nouvelle branche Git ?")

# Test 4 : pas besoin d'outil, le LLM répond directement
agent("C'est quoi la capitale de la France ?")