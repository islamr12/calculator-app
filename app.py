from flask import Flask, render_template, request

app = Flask(__name__)

def to_float(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", result=None, error=None)

@app.route("/calc", methods=["POST"])
def calc():
    a = to_float(request.form.get("a"))
    b = to_float(request.form.get("b"))
    op = request.form.get("op")

    if a is None or b is None:
        return render_template("index.html", result=None, error="Please enter valid numbers.")

    if op == "add":
        res = a + b
    elif op == "subtract":
        res = a - b
    elif op == "multiply":
        res = a * b
    elif op == "divide":
        if b == 0:
            return render_template("index.html", result=None, error="Division by zero.")
        res = a / b
    else:
        return render_template("index.html", result=None, error="Unknown operation.")

    return render_template("index.html", result=res, error=None)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
