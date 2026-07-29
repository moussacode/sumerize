# Évaluation des modèles candidats pour l'API de résumé automatique

## Contexte

L'objectif est de développer une API d'intelligence artificielle capable de générer automatiquement des résumés clairs et structurés à partir de documents longs tels que des contrats, des conditions générales ou des rapports d'appels d'offres.

Deux modèles disponibles sur le Hub Hugging Face ont été étudiés :

- `csebuetnlp/mT5_multilingual_XLSum`
- `mistralai/Mistral-7B-Instruct-v0.3`

L'objectif de cette évaluation est de comparer leurs capacités en termes de qualité de résumé, contraintes techniques, ressources nécessaires et facilité d'intégration dans une API FastAPI.

---

# Modèle 1 : csebuetnlp/mT5_multilingual_XLSum

## Informations générales

**Nom sur Hugging Face :**

`csebuetnlp/mT5_multilingual_XLSum`

**Lien :**

https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum

**Architecture :**

mT5 (Multilingual Text-To-Text Transfer Transformer).

Ce modèle est basé sur l'architecture T5 de type **Encodeur-Décodeur**.  
Il transforme un texte d'entrée en une nouvelle séquence de texte correspondant au résumé généré.

**Type de tâche :**

- Résumé automatique (Summarization)
- Génération de texte (Text-to-Text Generation)

**Développeur :**

BUET CSE NLP Group

**Modèle de base :**

`google/mt5-base`

**Nombre de paramètres :**

Environ **580 millions de paramètres**.

---

# Licence

**Licence :**

Non spécifiée clairement sur la page officielle du modèle.

**Usage commercial :**

À vérifier selon les conditions associées au modèle et au modèle de base `google/mt5-base`.

---

# Contraintes techniques

## Langues supportées

Modèle multilingue entraîné sur le dataset **XL-Sum**.

Il supporte plusieurs langues dont :

- Français
- Anglais
- Arabe
- Espagnol
- Allemand
- Plusieurs autres langues

---

## Longueur maximale du contexte

La longueur maximale recommandée en entrée est d'environ :

**512 tokens**

La limite concerne les tokens et non le nombre de caractères.

Les documents longs comme :

- contrats,
- rapports,
- appels d'offres,

nécessitent donc une stratégie de découpage (**chunking**) avant traitement.

---

## Limitations


- L'exécution peut être lente sur CPU.
- Une accélération GPU améliore fortement les performances.

---

# Avantages

- Spécialisé dans la tâche de résumé automatique.
- Support multilingue avec prise en charge du français.
- Génère des résumés abstraits en reformulant le contenu.
- Taille raisonnable pour un déploiement dans une API.
- Moins gourmand en ressources qu'un modèle de plusieurs milliards de paramètres.
- Bon compromis entre qualité et coût d'exécution.

---

# Inconvénients

- Fenêtre de contexte limitée.
- Temps d'inférence plus élevé avec uniquement un processeur CPU.

---

# Modèle 2 : mistralai/Mistral-7B-Instruct-v0.3

## Informations générales

**Nom sur Hugging Face :**

`mistralai/Mistral-7B-Instruct-v0.3`

**Lien :**

https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3

**Développeur :**

Mistral AI

**Architecture :**

Transformer de type **Decoder-only (Causal Language Model)**.

Contrairement au modèle mT5 qui utilise une architecture Encodeur-Décodeur spécialisée dans la transformation texte → texte, Mistral génère le texte de manière auto-régressive.

**Type de tâche :**

- Génération de texte
- Assistant conversationnel
- Résolution de problèmes
- Résumé avec instruction

**Nombre de paramètres :**

Environ **7,3 milliards de paramètres**.

**Taille du modèle :**

Environ **14,5 Go** en précision FP16/BF16.

---

# Licence

**Licence :**

Apache License 2.0

**Usage commercial :**

Autorisé.

La licence permet :

- utilisation commerciale,
- modification,
- redistribution,

dans le respect des conditions de la licence.

---

# Contraintes techniques

## Ressources nécessaires

Le modèle nécessite beaucoup plus de ressources que mT5.

En version complète :

- environ 15 à 16 Go de VRAM minimum pour une utilisation locale.


---


# Avantages

- Fenêtre de contexte importante (jusqu'à 32K tokens selon la configuration).
- Très bonne capacité de compréhension générale.
- Peut suivre des instructions complexes.
- Adapté aux assistants IA avancés.

---

# Inconvénients

- Très gourmand en ressources.
- Déploiement plus difficile sur un serveur classique.
- Temps et coût d'inférence plus élevés.
- Pas spécialisé uniquement dans le résumé automatique.

---

# Choix final

## Modèle retenu : `csebuetnlp/mT5_multilingual_XLSum`

Le modèle **mT5_multilingual_XLSum** a été retenu pour cette API de résumé automatique.

### Justifications :

- Il est spécialisé dans la génération de résumés.
- Il supporte plusieurs langues dont le français.
- Sa taille permet un déploiement plus simple dans une API FastAPI.
- Il offre un bon équilibre entre qualité de résumé et consommation de ressources.
- Il est plus adapté à un service de résumé automatique que Mistral-7B qui est un modèle généraliste.
