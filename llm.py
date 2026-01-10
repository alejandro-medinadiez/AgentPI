

#region --- Imports -----------------------------------------------------------

import requests

from config import MODEL, OLLAMA_URL


#endregion --------------------------------------------------------------------



#region --- Api Call ----------------------------------------------------------



def call_ollama(prompt: str, system: str = "") -> str:
    """
        Calls Ollama Api and returns the response.
    """

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "system": system,
        "stream": False,
        "options": {
            "stop": ["Observation:", "Observation :", "\nUser:"]  # Forces stop
        }
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.RequestException as e:
        return f"Error calling Ollama: {e}"


#endregion --------------------------------------------------------------------
