# 🤖 Project IA — Parcours d'apprentissage AI Engineering

> Apprentissage autodidacte et pratique pour devenir développeuse IA, à travers la construction d'outils concrets avec Python et l'API Groq (gratuite).

---

## 🎯 Objectif

Passer d'un usage simple de l'IA par prompt (chat) à une vraie maîtrise technique : appeler des LLMs par API, maîtriser le prompt engineering avancé, connecter un LLM à ses propres données (RAG), puis construire des agents autonomes.

---

## 🗂️ Structure du projet

```
project-ia/
│
├── venv/                              ← environnement virtuel Python
│
├── 00_api_groq/
│   ├── chat.py                        ← chatbot avec mémoire de conversation
│   └── README_api_groq.md
│
├── 01_prompt_engineering/
│   ├── chat-prompt.py                 ← few-shot : analyseur de code
│   ├── cot.py                         ← chain-of-thought : détection de bugs
│   ├── structured.py                  ← structured output : réponse JSON
│   └── README_prompt_engineering.md
│
├── 02_rag/
│   ├── rag.py                         ← RAG exemple FAQ RH
│   ├── rag_git.py                     ← RAG exemple procédures Git
│   └── README_rag.md
│
└── README.md                          ← ce fichier (sommaire global)
```

---

## 📚 Sommaire des niveaux

### ✅ Niveau 0 — API Groq & Fondations LLM
📄 Voir [`README_api_groq.md`](./00_api_groq/README_api_groq.md)

```
- C'est quoi un LLM, un token, la temperature, les roles
- Premier appel API en Python
- Chatbot avec mémoire de conversation (historique de messages)
```

---

### ✅ Niveau 1 — Prompt Engineering Avancé
📄 Voir [`README_prompt_engineering.md`](./01_prompt_engineering/README_prompt_engineering.md)

```
- System prompt puissant (cahier des charges précis)
- Few-shot (apprendre par l'exemple)
- Chain-of-Thought (forcer le raisonnement étape par étape)
- Structured Output (réponse en JSON exploitable dans le code)
```

---

### ✅ Niveau 2 — RAG (Retrieval-Augmented Generation)
📄 Voir [`README_rag.md`](./02_rag/README_rag.md)

```
- Embeddings (transformer du texte en vecteurs de sens)
- Recherche par similarité (np.dot, argsort, top_k)
- Connecter un LLM à une base de connaissance personnalisée
- Éviter les hallucinations en limitant le LLM au contexte fourni
```

---

### 🔜 Niveau 3 — Agents IA *(à venir)*

```
- LLM + outils + mémoire + boucle de décision
- Frameworks : LangGraph, CrewAI, AutoGen
- MCP (Model Context Protocol)
- Agents capables d'agir, pas juste de répondre
```

---

## 🛠️ Stack technique globale

| Outil | Usage |
|---|---|
| Python 3.9 | Langage principal |
| Groq API | Appels LLM (gratuit) |
| `llama-3.3-70b-versatile` | Modèle LLM utilisé |
| `sentence-transformers` | Embeddings (gratuit, en local) |
| `numpy` | Calcul de similarité vectorielle |

---

## ⚙️ Installation globale

```bash
python3 -m venv venv
source venv/bin/activate
pip install groq sentence-transformers numpy
```

---

## 🔑 Configuration

Créer un compte gratuit sur [console.groq.com](https://console.groq.com), générer une clé API (`gsk_...`), et la renseigner dans chaque script.

⚠️ Ne jamais committer une clé API en clair sur GitHub — utiliser une variable d'environnement (`.env`) en production.

---

## 💡 Philosophie de ce parcours

> Le prompt engineering et le RAG, ce n'est pas du code magique à mémoriser — c'est comprendre **le concept**, savoir **quoi chercher**, et **adapter** des patterns existants à de nouveaux cas d'usage.

---

*Parcours en cours — AI Engineering Roadmap* 🚀