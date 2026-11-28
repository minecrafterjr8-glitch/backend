from flask import Flask, render_template
import random

app = Flask(__name__)


@app.route("/")
def hello_world():
    return render_template("index.html")


@app.route('/coin', methods=['GET'])
def coin():
    result = random.choice(['арёл', 'Решка'])
    return result


app.run(debug=True, host="0.0.0.0")
