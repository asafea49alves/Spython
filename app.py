from flask import Flask
import main

app = Flask(__name__)

@app.route("/")
def hello():
    return main.GetImage()

if __name__ == "__main__":
    app.run()

