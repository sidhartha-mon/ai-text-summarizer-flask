from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Hugging Face API endpoint
API_URL = "https://router.huggingface.co/hf-inference/models/facebook/bart-large-cnn"

# Put your Hugging Face token here
import os

headers = {
    "Authorization": f"Bearer {os.getenv('HF_TOKEN')}"
}

def summarize(text):
    payload = {
        "inputs": text
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        data = response.json()

        if isinstance(data, list) and "summary_text" in data[0]:
            return data[0]["summary_text"]

        elif isinstance(data, dict) and "error" in data:
            return "API Error: " + data["error"]

        else:
            return "Unexpected response: " + str(data)

    except Exception as e:
        return "Request failed: " + str(e)


@app.route("/", methods=["GET", "POST"])
def home():
    summary = ""

    if request.method == "POST":
        text = request.form["text"]
        summary = summarize(text)

    return render_template("index.html", summary=summary)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)