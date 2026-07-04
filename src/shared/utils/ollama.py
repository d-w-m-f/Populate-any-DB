import os
import json
import aiohttp
from typing import List, Dict, Any

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2:1b")

async def generate_mock_data(prompt: str) -> List[Dict[str, Any]]:
    """
    Calls the local Ollama instance to generate mock data.
    Expects the prompt to instruct the LLM to return a JSON array of objects.
    """
    url = f"{OLLAMA_BASE_URL}/api/generate"
    
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    ret = []
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload, timeout=120) as response:
                response.raise_for_status()
                data = await response.json()
                
                content = data.get("response", "[]")
                
                try:
                    ret = json.loads(content)
                    if isinstance(ret, dict):
                        ret = [ret]
                except json.JSONDecodeError:
                    print(f"Failed to parse JSON from Ollama: {content}")
        
        if not ret:
            raise Exception("No data generated from Ollama")
            
        return ret
    except Exception as e:
        print(f"Error communicating with Ollama: {e}")
        raise e

async def check_ollama_health() -> bool:
    """
    Checks if Ollama is reachable.
    """
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(OLLAMA_BASE_URL, timeout=5) as response:
                return response.status == 200
    except:
        return False
