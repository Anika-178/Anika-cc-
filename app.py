from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello from SDP!'

if __name__ == '__main__':
    app.run(host='0.0.0.touch test_app.py0', port=int(os.getenv('PORT', 5000)))