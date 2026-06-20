# pyrefly: ignore [missing-import]
import google.generativeai as genai
# pyrefly: ignore [missing-import]
import os
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def ask_gemini(question, df):

    prompt = f"""
    You are an Expert Data Analyst. 
    Your job is to answer the user's question EXACTLY based on the dataset provided.
    Do NOT guess. Do NOT make up numbers. Only use the exact statistics provided below.

    --- DATASET OVERVIEW ---
    Total Rows: {df.shape[0]}
    Total Columns: {df.shape[1]}
    Columns: {df.columns.tolist()}

    --- STATISTICAL SUMMARY OF ENTIRE DATASET ---
    (This contains the exact mean, min, max, and unique counts for every column)
    {df.describe(include='all').to_string()}

    --- FIRST 10 ROWS (For context on data formats) ---
    {df.head(10).to_string()}

    --- USER QUESTION ---
    {question}

    Provide a highly accurate, direct answer using only the data above.
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        if "API_KEY" in str(e) or "ADC" in str(e):
            return "⚠️ Please add your GEMINI_API_KEY to the .env file to use the AI Assistant."
        return f"⚠️ An error occurred with the AI Assistant: {str(e)}"