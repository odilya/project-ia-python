from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
import os
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model_embedding = SentenceTransformer('all-MiniLM-L6-v2')

documents = [
    "Pour créer un nouveau dépôt Git, utilise la commande 'git init' dans ton dossier de projet.",
    
    "Pour ajouter des fichiers modifiés à la zone de staging, utilise 'git add .' pour tout ajouter, ou 'git add nom_fichier' pour un fichier précis.",
    
    "Pour valider tes modifications avec un message, utilise 'git commit -m \"ton message\"'. Le message doit décrire clairement le changement effectué.",
    
    "Pour envoyer tes commits vers le dépôt distant, utilise 'git push origin nom_de_branche'.",
    
    "Pour créer une nouvelle branche, utilise 'git checkout -b nom_de_branche'. Cela crée la branche et bascule dessus directement.",
    
    "En cas de conflit de fusion, Git affiche des marqueurs <<<<<<< dans le fichier concerné. Il faut éditer manuellement le fichier pour choisir quelle version garder, puis faire 'git add' et 'git commit'.",
    
    "Pour annuler le dernier commit sans perdre les modifications, utilise 'git reset --soft HEAD~1'.",
    
    "La convention de nommage des commits recommandée est : 'feat:' pour une nouvelle fonctionnalité, 'fix:' pour une correction de bug, 'docs:' pour la documentation.",
]

print("Création des embeddings...")
embeddings_documents = model_embedding.encode(documents)

def rechercher_documents_pertinents(question, top_k=2):
    embeddings_question = model_embedding.encode([question])
    similarites = np.dot(embeddings_documents, embeddings_question.T).flatten()
    indices_top = np.argsort(similarites)[::-1][:top_k]
    return [documents[i] for i in indices_top]

print("\nChatbot RH prêt ! Tape 'quitter pour arrêter.\n")

while True:
    question = input("Toi : ")

    if question.lower() == "quitter":
        break

    documents_pertinents = rechercher_documents_pertinents(question)

    print(f"\n Documents trouvés : {documents_pertinents}\n")

    contexte = "\n".join(documents_pertinents)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role" : "system",
                "content" : """
Tu es une assistante technique experte en Git et déploiement.
COMPORTEMENT :
- Tu réponds UNIQUEMENT en te basant sur le contexte fourni
- Tu donnes toujours la commande Git exacte si elle existe dans le contexte
- Tu réponds en français, de manière claire et directe

FORMAT DE RÉPONSE :
- Explication courte
- La commande Git entre backticks si pertinente

LIMITE :
- Si l'information n'est pas dans le contexte fourni, dis clairement
"Je n'ai pas cette information dans ma base de connaissance"
- Tu ne dois jamais inventer une commande qui n'est pas dans le contexte
"""
            },
            {
                "role" : "user",
                "content" : f"""
                Contexte :
                {contexte}
                Question : {question}
                """
            }
        ]
    )

    print(f"IA : {response.choices[0].message.content}\n")