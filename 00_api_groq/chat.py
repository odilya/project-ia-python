import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()  # charge les variables du fichier .env

# Tu connectes ton code au LLM avec ta clé
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# La mémoire de la conversation
historique = [
    {
        "role": "system",
        "content": "Tu es une assistante experte en Python. Tu réponds toujours en français."
    }
]

print("Chatbot prêt ! Tape 'quitter' pour arrêter.\n")

# Boucle infinie — le chat continue jusqu'à ce que tu tapes 'quitter'
while True:

    # Tu tapes ta question dans le terminal
    question = input("Toi : ")

    # Condition de sortie
    if question.lower() == "quitter":
        print("Au revoir !")
        break

    # On ajoute ta question à l'historique
    historique.append({
        "role": "user",
        "content": question
    })

    # On envoie TOUT l'historique au LLM
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=historique
    )

    # On récupère la réponse
    reponse = response.choices[0].message.content

    # On ajoute la réponse à l'historique (pour la mémoire !)
    historique.append({
        "role": "assistant",
        "content": reponse
    })

    print(f"\nIA : {reponse}\n")