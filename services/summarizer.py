import os

from dotenv import load_dotenv
from transformers import pipeline, AutoTokenizer
from fastapi import HTTPException


# Chargement des variables d'environnement depuis le fichier .env
load_dotenv()


# Nom du modèle Hugging Face utilisé pour le résumé automatique
# Si MODEL_NAME n'existe pas dans le .env, on utilise le modèle par défaut
MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "csebuetnlp/mT5_multilingual_XLSum"
)


# Nombre maximum de tokens autorisés en entrée
# Cette limite évite d'envoyer au modèle un texte trop long
MAX_TOKENS = int(
    os.getenv("MAX_TOKENS", 500)
)


# Longueur maximale du résumé généré
SUMMARY_MAX_LENGTH = int(
    os.getenv("SUMMARY_MAX_LENGTH", 200)
)


# Longueur minimale du résumé généré
SUMMARY_MIN_LENGTH = int(
    os.getenv("SUMMARY_MIN_LENGTH", 50)
)


# Chargement du tokenizer associé au modèle
# Le tokenizer transforme le texte en tokens compréhensibles par le modèle IA
#
# use_fast=False est utilisé car mT5 utilise SentencePiece
# et évite certains problèmes de conversion du tokenizer rapide.
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME,
    use_fast=False
)


# Création de la pipeline Hugging Face de résumé automatique
#
# La pipeline permet d'utiliser directement le modèle
# sans gérer manuellement :
# - la tokenisation
# - l'inférence
# - la génération du texte
summarizer = pipeline(
    "summarization",
    model=MODEL_NAME
)


def check_text_length(text):
    """
    Vérifie que le texte envoyé respecte la limite
    maximale de tokens acceptée par le modèle.

    Args:
        text (str): Texte à analyser

    Returns:
        str: Texte validé

    Raises:
        HTTPException 400 si le texte dépasse la limite
    """


    # Transformation du texte en tokens avec le tokenizer
    # truncation=False permet de compter tous les tokens
    # sans couper automatiquement le texte
    tokens = tokenizer(
        text,
        truncation=False
    )["input_ids"]


    print("Nombre tokens :", len(tokens))


    # Vérification de la limite maximale
    if len(tokens) > MAX_TOKENS:

        raise HTTPException(
            status_code=400,
            detail=(
                f"Texte trop long : {len(tokens)} tokens. "
                f"Limite autorisée : {MAX_TOKENS}"
            )
        )


    return text



def summarize_chunk(text):
    """
    Génère un résumé à partir d'un texte.

    Args:
        text (str): Texte source

    Returns:
        str: Résumé généré par le modèle
    """


    # Informations utiles pour le debug
    print("Nombre caractères :", len(text))
    print("Début texte :", text[:200])


    # Vérification de la taille du texte avant envoi au modèle
    check_text_length(text)


    # Appel du modèle Hugging Face
    #
    # max_length :
    # longueur maximale du résumé généré
    #
    # min_length :
    # longueur minimale du résumé généré
    #
    # do_sample=False :
    # génération déterministe,
    # le modèle produit toujours un résultat similaire
    result = summarizer(
        text,
        max_length=SUMMARY_MAX_LENGTH,
        min_length=SUMMARY_MIN_LENGTH,
        do_sample=False
    )


    # La pipeline retourne une liste de dictionnaires
    # Exemple :
    # [{"summary_text": "Résumé généré"}]
    return result[0]["summary_text"]



def summarize_document(chunks):
    """
    Fonction principale utilisée par l'API.

    Elle reçoit un document ou un morceau de document
    et retourne son résumé.

    Args:
        chunks (str): Texte à résumer

    Returns:
        str: Résumé final
    """


    # Appel de la fonction de résumé
    summary = summarize_chunk(chunks)


    return summary