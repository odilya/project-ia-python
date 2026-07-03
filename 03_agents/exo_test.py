from groq import Groq
import os 
import numpy as np
import requests 
import json
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def calculatrice(calcul):
    resultat = eval(calcul)
    return f'Le calcul {calcul} = {resultat}'

def get_meteo(ville):
    url = f"https://wttr.in/{ville}?format=3&lang=fr"
    response = requests.get(url)
    return response.text

def assistant_git(question):
    documents = [
        "Pour créer un nouveau dépôt Git, utilise la commande 'git init' dans ton dossier de projet.",
        "Pour ajouter des fichiers modifiés à la zone de staging, utilise 'git add .' pour tout ajouter, ou 'git add nom_fichier' pour un fichier précis.",
        "Pour valider tes modifications avec un message, utilise 'git commit -m \"ton message\"'.",
        "Pour envoyer tes commits vers le dépôt distant, utilise 'git push origin nom_de_branche'.",
        "Pour créer une nouvelle branche, utilise 'git checkout -b nom_de_branche'.",
        "Pour annuler le dernier commit sans perdre les modifications, utilise 'git reset --soft HEAD~1'.",
    ]
    resultats = []
    for document in documents :
        if question in document:
            resultats.append(document)
    return resultats
        
fonctions_disponibles = {
    "calculatrice" : calculatrice,
    "get_meteo" : get_meteo,
    "assistant_git" : assistant_git
}

fonction = fonctions_disponibles["calculatrice"]


{
    "type" : "function",
    "function" : {
        "name" : "calculatrice",
        "description" : "utilise cet outil pour calculer une expression mathématique.",
        "parameters" : {
            "type" : "object",
            "properties" : {
                "calcul" : {
                    "type" : "string",
                    "description" : "L'expression mathématique à calculer, ex '128 * 47"

                }
            },
            "required" : ["calcul"]
        }
    }
}

{
    "type" : "function",
    "function" : {
        "name" : "get_meteo",
        "description" : "Utilise cet outil pour obtenir la météo actuelle d'une ville. Fournis uniquement le nom de la ville en paramètre.",
        "parameters" : {
            "type" : "object",
            "properties" : {
                "ville" : {
                    "type" : "string",
                    "description" : "La météo d'une ville à trouver, ex 'Paris'"

                }
            },
            "required" : ["ville"]
        }
    }
}


{
    "type" : "function",
    "function" : {
        "name" : "assistant_git",
        "description" : "Utilise cet outil pour répondre aux questions sur les commandes Git",
        "parameters" : {
            "type" : "object",
            "properties" : {
                "question" : {
                    "type" : "string",
                    "description" : "La question sur Git à poser,  ex 'comment créer un repo avec git'"

                }
            },
            "required" : ["question"]
        }
    }
}



print(fonction("12 + 12"))


print(calculatrice("120 + 100"))
print(get_meteo("Paris"))
print(assistant_git("commits"))