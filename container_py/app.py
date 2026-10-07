from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "hello from containerized flask ci!"

if __name__ == "__main__":
    app.run()
