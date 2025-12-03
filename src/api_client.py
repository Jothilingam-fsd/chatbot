import requests

API_URL = "http://localhost:3000/api/v1/prediction/94a0184a-cc40-4190-8454-9d3849fce301"

def ask_flowise(question: str):
    try:
        response = requests.post(API_URL, json={"question": question})
        data = response.json()

        # Flowise response formatting
        if "text" in data:
            return data["text"]

        return str(data)

    except Exception as e:
        return f"Error: {str(e)}"
