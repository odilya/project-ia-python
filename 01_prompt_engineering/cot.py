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

print(calculer_moyenne([]))
"""

# --- SANS Chain-of-Thought ---
sans_cot = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "Tu es une experte Python. Tu réponds en français."
        },
        {
            "role": "user",
            "content": f"Est-ce que ce code a un bug ? \n\n{code_a_analyser}"
        }
    ]
)

# --- AVEC Chain-of-Thought ---
avec_cot = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "Tu es une experte Python. Tu réponds en français."
        },
        {
            "role": "user",
            "content": f"""
            Analyse ce code pour trouver des bugs.

            Suis ces étapes dans ta réponse :
            1. Lis le code ligne par ligne et explique ce que chaque ligne fait
            2. Identifie les cas limites possibles
            3. Conclus s'il y a un bug ou non et pourquoi

            Code :
            {code_a_analyser}
            """
        }
    ]
)

print("=" * 50)
print("SANS Chain-of-Thought :")
print("=" * 50)
print(sans_cot.choices[0].message.content)

print("\n" + "=" * 50)
print("AVEC Chain-of-Thought :")
print("=" * 50)
print(avec_cot.choices[0].message.content)