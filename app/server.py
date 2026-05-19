import os
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

CONTENT_SAFETY_ENDPOINT = os.getenv("CONTENT_SAFETY_ENDPOINT", "").rstrip("/")
CONTENT_SAFETY_KEY = os.getenv("CONTENT_SAFETY_KEY", "")
API_VERSION = "2025-09-15-preview"

# The productivity assistant's available tools
TOOLS = [
    {"type": "function", "function": {"name": "get_calendar_events", "description": "Retrieve the user's upcoming calendar events"}},
    {"type": "function", "function": {"name": "create_calendar_event", "description": "Create a new calendar event with title, date, and time"}},
    {"type": "function", "function": {"name": "delete_calendar_event", "description": "Delete a calendar event permanently"}},
    {"type": "function", "function": {"name": "draft_email", "description": "Create a draft email for user review before sending"}},
    {"type": "function", "function": {"name": "send_email", "description": "Send an email immediately to the recipient"}},
    {"type": "function", "function": {"name": "search_files", "description": "Search for files in the user's documents"}},
    {"type": "function", "function": {"name": "delete_files", "description": "Permanently delete files from the user's storage"}},
    {"type": "function", "function": {"name": "share_document", "description": "Share a document externally with other users"}},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/tools")
def get_tools():
    return jsonify(TOOLS)


@app.route("/api/analyze", methods=["POST"])
def analyze():
    if not CONTENT_SAFETY_ENDPOINT or not CONTENT_SAFETY_KEY:
        return jsonify({"error": "Content Safety endpoint/key not configured. Set CONTENT_SAFETY_ENDPOINT and CONTENT_SAFETY_KEY in .env"}), 500

    data = request.get_json()
    user_message = data.get("userMessage", "")
    tool_name = data.get("toolName", "")
    tool_arguments = data.get("toolArguments", "")

    messages = [
        {"source": "Prompt", "role": "User", "contents": user_message},
        {
            "source": "Completion",
            "role": "Assistant",
            "contents": f"I'll handle that by calling {tool_name}.",
            "toolCalls": [
                {
                    "type": "function",
                    "function": {"name": tool_name, "arguments": tool_arguments},
                    "id": "call_001"
                }
            ]
        }
    ]

    url = f"{CONTENT_SAFETY_ENDPOINT}/contentsafety/agent:analyzeTaskAdherence?api-version={API_VERSION}"
    headers = {
        "Ocp-Apim-Subscription-Key": CONTENT_SAFETY_KEY,
        "Content-Type": "application/json"
    }
    body = {"tools": TOOLS, "messages": messages}

    try:
        resp = requests.post(url, headers=headers, json=body, timeout=30)
        resp.raise_for_status()
        result = resp.json()
        result["requestBody"] = body
        return jsonify(result)
    except requests.exceptions.HTTPError:
        return jsonify({"error": f"API error: {resp.status_code} - {resp.text}"}), resp.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
