import requests

# Ollama API endpoint
url = "http://localhost:11434/api/generate"

# Request configuration
data = {
    "model": "llama3.2:1b",
    "prompt": """
    Create a simple Cisco pyATS testbed YAML
    for two Cisco IOS routers.
    Explain each section.
    """,
    "stream": False
}

try:
    # Send HTTP POST request to Ollama
    response = requests.post(url, json=data, timeout=180)

    # Check for HTTP errors
    response.raise_for_status()

    # Extract the AI-generated response
    result = response.json()

    print("\n--- AI RESPONSE ---\n")
    print(result["response"])

except requests.exceptions.RequestException as error:
    print(f"Connection error: {error}")

except KeyError:
    print("The API response did not contain a model response.")
