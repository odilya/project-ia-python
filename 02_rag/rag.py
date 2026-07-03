from groq import Groq
from sentence_transformers import SentenceTransformer
import numpy as np
import os
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Modèle qui transforme le texte en embeddings (vecteurs)
model_embedding = SentenceTransformer('all-MiniLM-L6-v2')

# --- Notre "base de connaissance" (normalement ça vient d'un PDF, etc.) ---
documents = [
    "La politique de télétravail autorise 2 jours par semaine en remote, à valider avec son manager.",
    "Les congés payés doivent être demandés au moins 2 semaines avant la date de départ.",
    "Le remboursement des frais de transport se fait via la note de frais mensuelle, plafonné à 75 euros.",
    "La période d'essai pour un poste de développeur est de 3 mois, renouvelable une fois.",
    "Les tickets restaurant sont d'une valeur de 10 euros, dont 60% pris en charge par l'entreprise.",
    "En cas d'arrêt maladie, il faut prévenir son manager dans les 48h et envoyer le justificatif RH.",
]

# --- Étape 1 : on transforme chaque document en embedding ---
print("Création des embeddings...")
embeddings_documents = model_embedding.encode(documents)

# --- Fonction de recherche par similarité ---
def rechercher_documents_pertinents(question, top_k=2):
    # On transforme la question en embedding aussi
    embedding_question = model_embedding.encode([question])

    # On calcule la similarité entre la question et chaque document
    similarites = np.dot(embeddings_documents, embedding_question.T).flatten()

    # On récupère les index des documents les plus pertinents
    indices_top = np.argsort(similarites)[::-1][:top_k]

    return [documents[i] for i in indices_top]


# --- Boucle de chat avec RAG ---
print("\nChatbot RH prêt ! Tape 'quitter' pour arrêter.\n")

while True:
    question = input("Toi : ")

    if question.lower() == "quitter":
        break

    # 1. On cherche les documents pertinents
    documents_pertinents = rechercher_documents_pertinents(question)

    print(f"\n🔍 Documents trouvés : {documents_pertinents}\n")

    # 2. On construit le prompt avec le contexte trouvé
    contexte = "\n".join(documents_pertinents)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "Tu es une assistante RH. Réponds UNIQUEMENT en te basant sur le contexte fourni. Si l'information n'est pas dans le contexte, dis que tu ne sais pas."
            },
            {
                "role": "user",
                "content": f"""
                Contexte :
                {contexte}

                Question : {question}
                """
            }
        ]
    )

    print(f"IA : {response.choices[0].message.content}\n")