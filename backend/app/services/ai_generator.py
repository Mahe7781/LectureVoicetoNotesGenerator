import time
import random
from google import genai
from google.genai import types
from ..config import Config
import json

# Configure Gemini with new API
def get_client():
    if Config.GEMINI_API_KEY:
        return genai.Client(api_key=Config.GEMINI_API_KEY)
    return None

client = get_client()

def generate_content_with_retry(model, contents, retries=3, initial_delay=5):
    """
    Wraps 'client.models.generate_content' with exponential backoff for 429 errors.
    """
    if not client:
        raise Exception("Gemini Client not initialized")
        
    delay = initial_delay
    for attempt in range(retries):
        try:
            return client.models.generate_content(model=model, contents=contents)
        except Exception as e:
            error_str = str(e)
            if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                if attempt == retries - 1:
                    raise e
                print(f"Quota exceeded. Retrying in {delay} seconds... (Attempt {attempt+1}/{retries})")
                time.sleep(delay)
                delay *= 2  # Exponential backoff
                delay += random.uniform(0, 1) # Add jitter
            else:
                raise e
    return None

def generate_summary(text: str) -> str:
    """
    Generates a summary of the provided text using Google Gemini.
    """
    if not Config.GEMINI_API_KEY or not client:
        return "Gemini API Key not configured. Unable to generate summary."
        
    try:
        response = generate_content_with_retry(
            model='gemini-flash-latest',
            contents=f"Please provide a medium-length summary (approx 200-300 words) of the following lecture text. Focus on the main ideas and flow of the lecture. IMPORTANT: Respond strictly in ENGLISH, even if the transcript is in another language:\n\n{text}",
            retries=4,
            initial_delay=10
        )
        return response.text
    except Exception as e:
        print(f"Error generating summary: {e}")
        return f"Error generating summary: {str(e)}"

def generate_key_points(text: str) -> list:
    """
    Extracts key points from the lecture text as a list.
    """
    if not Config.GEMINI_API_KEY or not client:
        return ["Gemini API Key not configured."]
        
    try:
        prompt = f"""Extract the 5-7 most important key points from this lecture transcript.
        Keep each point concise (1-2 sentences).
        IMPORTANT: Respond strictly in ENGLISH, even if the transcript is in another language.
        Return ONLY a JSON array of strings.
        
        Transcript:
        {text[:6000]}"""  # Increased limit slightly for better context
        
        response = generate_content_with_retry(
            model='gemini-flash-latest',
            contents=prompt,
            retries=4,
            initial_delay=10
        )
        
        # Try to parse JSON from response
        result_text = response.text.strip()
        # Remove markdown code blocks if present
        if result_text.startswith('```'):
            result_text = result_text.split('```')[1]
            if result_text.startswith('json'):
                result_text = result_text[4:]
        
        key_points = json.loads(result_text.strip())
        return key_points if isinstance(key_points, list) else [result_text]
    except Exception as e:
        print(f"Error generating key points: {e}")
        # Fallback: extract manually from text
        return ["Error extracting key points. Please check the transcript."]

def generate_flashcards(text: str, count: int = 5) -> list:
    """
    Generates flashcards from the lecture text.
    Returns a list of dictionaries with 'question' and 'answer' keys.
    """
    if not Config.GEMINI_API_KEY or not client:
        return [{"question": "API Key Missing", "answer": "Gemini API Key not configured."}]
        
    try:
        prompt = f"""Create {count} flashcards from this lecture transcript for studying.
        IMPORTANT: Respond strictly in ENGLISH, even if the transcript is in another language.
        Return ONLY a JSON array of objects, where each object has "question" and "answer" fields.
        Example: [{{"question": "What is X?", "answer": "X is..."}}, {{"question": "Why Y?", "answer": "Because..."}}]
        
        Transcript:
        {text[:4000]}"""
        
        response = generate_content_with_retry(
            model='gemini-flash-latest',
            contents=prompt,
            retries=4,
            initial_delay=10
        )
        
        # Try to parse JSON from response
        result_text = response.text.strip()
        # Remove markdown code blocks if present
        if result_text.startswith('```'):
            result_text = result_text.split('```')[1]
            if result_text.startswith('json'):
                result_text = result_text[4:]
        
        flashcards = json.loads(result_text.strip())
        return flashcards if isinstance(flashcards, list) else []
    except Exception as e:
        print(f"Error generating flashcards: {e}")
        return [{"question": "Error", "answer": f"Failed to generate flashcards: {str(e)}"}]

def generate_quiz(text: str, count: int = 5) -> list:
    """
    Generates a multiple-choice quiz from the lecture text.
    Returns a list of dictionaries with 'question', 'options', and 'correct_answer' keys.
    """
    if not Config.GEMINI_API_KEY or not client:
        return [{"question": "API Key Missing", "options": ["A", "B", "C", "D"], "correct_answer": 0}]
        
    try:
        prompt = f"""Create {count} multiple-choice quiz questions from this lecture transcript.
        IMPORTANT: Respond strictly in ENGLISH, even if the transcript is in another language.
        Return ONLY a JSON array of objects with these fields:
        - "question": the question text
        - "options": array of 4 possible answers
        - "correct_answer": index (0-3) of the correct option
        
        Example: [{{"question": "What is X?", "options": ["A", "B", "C", "D"], "correct_answer": 0}}]
        
        Transcript:
        {text[:4000]}"""
        
        response = generate_content_with_retry(
            model='gemini-flash-latest',
            contents=prompt,
            retries=4,
            initial_delay=10
        )
        
        # Try to parse JSON from response
        result_text = response.text.strip()
        # Remove markdown code blocks if present
        if result_text.startswith('```'):
            result_text = result_text.split('```')[1]
            if result_text.startswith('json'):
                result_text = result_text[4:]
        
        quiz = json.loads(result_text.strip())
        return quiz if isinstance(quiz, list) else []
    except Exception as e:
        print(f"Error generating quiz: {e}")
        return [{"question": f"Error: {str(e)}", "options": ["A", "B", "C", "D"], "correct_answer": 0}]
