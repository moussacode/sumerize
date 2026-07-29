from fastapi import FastAPI, UploadFile, File
import shutil

from services.pdf_service import extract_text
from services.text_splitter import split_text
from services.summarizer import summarize_document



app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "API résumé opérationnelle"
    }


@app.post("/summarize")
def summarize_text(text):

    """
    Endpoint permettant de résumer directement
    un texte envoyé dans la requête.

    Utilisé lorsque l'utilisateur possède déjà
    le contenu texte 

    Args:
        text:
            Texte à résumer.

    Returns:
        Résumé généré.
    """
    
 # Vérification minimale
 # Évite d'envoyer un texte trop court au modèle
    if len(text) < 30:
        return 'Text trop cours'
   
    print(len(text))
    
    summaries = summarize_document(text)

    return {
       
        "summary": summaries
    }
