from flask import Flask, render_template, request, session
import random
import string

app = Flask(__name__)
app.secret_key = "secret"

# Generate text captcha
def generate_captcha():
    captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    session['captcha'] = captcha
    return captcha

# Generate math captcha
def generate_math():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    session['math'] = a + b
    return f"{a} + {b} = ?"

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    captcha = generate_captcha()
    math_q = generate_math()

    if request.method == "POST":
        user_captcha = request.form["captcha"]
        user_math = request.form["math"]

        if user_captcha == session.get("captcha") and int(user_math) == session.get("math"):
            message = "✅ Human Verified!"
        else:
            message = "❌ Verification Failed!"

    return render_template("index.html", captcha=captcha, math_q=math_q, message=message)

if __name__ == "__main__":
    app.run(debug=True)