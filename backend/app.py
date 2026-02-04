from flask import Flask, request, jsonify
from flask_cors import CORS
from google.cloud import dialogflow
import os

import uuid



app = Flask(__name__)
CORS (app)

# Path to the downloaded Dialogflow credentials

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv["GOOGLE_APPLICATION_CREDENTIALS"]


DIALOGFLOW_PROJECT_ID = "ag-xpvn" 
SESSION_ID = str(uuid.uuid4())
LANGUAGE_CODE = "en"





@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    # connect to Dialogflow
    session_client = dialogflow.SessionsClient()
    session = session_client.session_path(DIALOGFLOW_PROJECT_ID, SESSION_ID)

    text_input = dialogflow.TextInput(text=user_message, language_code=LANGUAGE_CODE)
    query_input = dialogflow.QueryInput(text=text_input)

    response = session_client.detect_intent(request={"session": session, "query_input": query_input})

    bot_reply = response.query_result.fulfillment_text
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
