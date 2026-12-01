from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '<br>'.join(f'2 x {i} = {2*i}' for i in range(1, 11))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))python3 app.py