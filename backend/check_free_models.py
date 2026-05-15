import requests
import json

def list_free_models():
    response = requests.get("https://openrouter.ai/api/v1/models")
    if response.status_code == 200:
        models = response.json().get("data", [])
        free_models = [m["id"] for m in models if m.get("pricing", {}).get("prompt") == "0" and m.get("pricing", {}).get("completion") == "0"]
        print("Free Models:")
        for m in free_models:
            print(m)
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    list_free_models()
