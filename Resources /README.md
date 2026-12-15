# Post-webinar resources: Local AI with Ollama

These three Python examples demonstrate how to interact with a locally running
Ollama instance through its REST API.

## 1. Prerequisites

- Install Ollama and make sure it is running.
- Download the example model:

  ollama pull llama3.2:1b


- Install Python 3 and the Python dependency:

  python -m pip install -r requirements.txt
 

The scripts use `http://localhost:11434`, which is the default Ollama API
address when Ollama runs on the same machine. If your Ollama server is on
another host, update `OLLAMA_BASE_URL` in each script.

## 2. Run the examples on powershell

python Ollama_Test.py
python OllamaScriptGen.py
python Ollama_GenVlan.py

## 3. What each script demonstrates

- **Ollama_Test.py** — Sends an HTTP GET request to `/api/tags` to check
  whether Ollama is reachable and list locally available models.
- **OllamaScriptGen.py** — Sends an HTTP POST request to `/api/generate`
  and asks the local model to produce an illustrative Cisco pyATS testbed YAML.
- **Ollama_GenVlan.py** — Uses the same generation endpoint to request Cisco
  IOS VLAN configuration guidance, explanations, and verification commands.

## Important notes

- These examples generate text; they do not connect to routers or switches.
- A small model may produce incomplete or inaccurate answers. Verify commands
  and syntax against the device platform and software version.
