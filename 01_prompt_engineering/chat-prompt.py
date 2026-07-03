import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()  

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "Tu es une experte code review Python. Tu réponds toujours en français."
        },
        {
            # Few-shot : on donne des exemples pour montrer le format attendu
            "role": "user",
            "content": """
            Voici des exemples d'analyse de code :

            Exemple 1 :
            Code : def addition(a, b): return a + b
            Analyse : ✅ BON — fonction claire, nommage correct, fait une seule chose

            Exemple 2 :
            Code : def f(x,y,z): return x*y+z/x-y
            Analyse : ❌ MAUVAIS — nom de fonction incompréhensible, pas d'espaces, logique confuse

            Exemple 3 :
            Code : liste = []; liste.append(1); liste.append(2)
            Analyse : ⚠️ MOYEN — fonctionne mais peut s'écrire liste = [1, 2] directement

            Maintenant analyse ce code en suivant exactement le même format :
            Code : def calculer(a, b): return a / b
            """
        }
    ]
)

print(response.choices[0].message.content)