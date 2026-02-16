import os
import json
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def analyze_article(text):
    """
    Analyzes a news article using OpenRouter to determine credibility,
    summarize content, and extract key facts.
    """
    if not text or len(text.strip()) < 50:
        return {
            "error": "Text is too short or empty. Please provide a valid article."
        }

    # Initialize ChatOpenAI with OpenRouter configuration
    chat = ChatOpenAI(
        model="openrouter/free", 
        temperature=0.3,
        max_retries=5,
        openai_api_base="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        default_headers={
            "HTTP-Referer": "http://localhost:8501", 
            "X-Title": "Fake News Detector"
        }
    )

    prompt = f"""
    Analyze the following news article for credibility, bias, and factual accuracy. 
    Provide the output in the following JSON format:
    {{
        "credibility_score": <number between 0 and 100>,
        "classification": "<Reliable | Unreliable | Satire | Opinion | Propaganda>",
        "summary": "<Concise summary of the article in 2-3 sentences>",
        "key_facts": ["<Fact 1>", "<Fact 2>", "<Fact 3>"],
        "reasoning": "<Brief explanation of the credibility score and classification>"
    }}

    Article Text:
    {text}
    """

    try:
        messages = [
            SystemMessage(content="You are an expert fact-checker and news analyst. You strictly output JSON."),
            HumanMessage(content=prompt)
        ]
        
        response = chat.invoke(messages)
        content = response.content
        
         # specific to some models that might return markdown code blocks
        if "```json" in content:
            content = content.replace("```json", "").replace("```", "")
        elif "```" in content:
            content = content.replace("```", "")
            
        return json.loads(content)

    except Exception as e:
        return {
            "error": f"An error occurred during analysis: {str(e)}"
        }
