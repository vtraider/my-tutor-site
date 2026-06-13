from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__, template_folder='../templates')

# Используем переменные окружения (настроим их в панели Vercel)
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN')
CHAT_ID = os.environ.get('CHAT_ID')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # ... (логика отправки как была раньше)
    return "<h3>Спасибо!</h3>"

# Важно для Vercel:
if __name__ == '__main__':
    app.run()