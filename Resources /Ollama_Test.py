"""
Check whether the local Ollama API is reachable and list downloaded models.

Requirements:
    pip install -r requirements.txt

Run:
    python Ollama_Test.py
"""

import requests

OLLAMA_BASE_URL = "http://localhost:11434"
TIMEOUT_SECONDS = 5


def main():
    url = f"{OLLAMA_BASE_URL}/api/tags"

    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
        payload = response.json()

        print("Ollama is running.")

        models = payload.get("models", [])
        if not models:
            print("No models found. Download one with: ollama pull llama3.2:1b")
            return

        print("\nAvailable models:")
        for model in models:
            print(f"- {model.get('name', 'Unknown model')}")

    except requests.exceptions.ConnectionError:
        print("Could not connect to Ollama.")
        print("Check that Ollama is installed and running.")
    except requests.exceptions.Timeout:
        print("The request timed out. Check the Ollama service and try again.")
    except requests.exceptions.RequestException as error:
        print(f"HTTP request failed: {error}")
    except ValueError:
        print("Ollama returned a response that was not valid JSON.")


if __name__ == "__main__":
    main()
