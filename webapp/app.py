from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route('/')
def f():
    hostname = socket.gethostname()
    return f"Hello from {hostname} (container: web_app)\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
