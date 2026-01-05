from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    marks = {
        "Jon": 45,
        "Subh": 99,
        "Mary": 45,
        "Joe": 67,
        "Alex": 90,
        "Lily": 100,
        "Hose": 1
    }
    return render_template("index.html", marks=marks)


app.run(debug=True)