import os
import requests
from flask import Flask, render_template_string
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

SLACK_TOKEN = os.getenv("SLACK_TOKEN")
SLACK_CHANNEL = os.getenv("SLACK_CHANNEL")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>Slack通知テスト</title>
    <style>
        body { background-color: #e6f7ff; font-family: sans-serif; text-align: center; padding: 50px; }
        button { background: #00aaff; color: white; padding: 15px 30px; border: none; border-radius: 12px; font-size: 18px; cursor: pointer; }
        button:hover { background: #0088cc; }
    </style>
</head>
<body>
    <h1>Slack通知テスト（水色UI）</h1>
    <form method="post" action="/send">
        <button type="submit">通知を送る</button>
    </form>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/send", methods=["POST"])
def send():
    headers = {"Authorization": f"Bearer {SLACK_TOKEN}"}
    data = {"channel": SLACK_CHANNEL, "text": "✅ テスト通知（水色UI版）"}
    requests.post("https://slack.com/api/chat.postMessage", headers=headers, data=data)
    return "Slackに通知を送りました！ 🎉"
   
if __name__ == "__main__":
    app.run(debug=True)