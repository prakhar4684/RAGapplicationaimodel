import getpass
import os

if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = "AIzaSyAJPlVSCg_uzaR8mPR6VCSFZyqWPtUXIfc"

from langchain_google_genai import GoogleGenerativeAIEmbeddings

def get_embedding():
       return  GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
