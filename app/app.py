from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form["statement"].lower().strip()

        if "good" in text or "happy" in text:
            result = "Positive"
        elif "bad" in text or "sad" in text:
            result = "Negative"
        else:
            result = "Neutral"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)








