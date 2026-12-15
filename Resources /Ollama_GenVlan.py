import requests

url = "http://localhost:11434/api/generate"

# Network engineering task
prompt = """
You are a Cisco network assistant.

Generate Cisco IOS commands to:
1. Create VLAN 10 named MANAGEMENT.
2. Create VLAN 20 named USERS.
3. Assign interface GigabitEthernet0/1 to VLAN 10.
4. Explain each command.

Do not execute the commands.
"""

data = {
    "model": "llama3.2:1b",
    "prompt": prompt,
    "stream": False
}

try:
    print("Contacting local AI...")

    response = requests.post(
        url,
        json=data,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    print("\n--- NETWORK ASSISTANT ---\n")
    print(result["response"])

except requests.exceptions.RequestException as error:
    print("Connection error:", error)

except (KeyError, ValueError):
    print("Invalid response from Ollama.")
