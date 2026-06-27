from flask import Flask, render_template, request
import random

app = Flask(__name__)

real = random.randint(1, 100)
attempts = 10


@app.route("/", methods=["GET", "POST"])
def home():
    global real, attempts

    message = ""

    if request.method == "POST":

        guess = int(request.form["num"])

        attempts -= 1

        if guess < real:
            message = "Too Low"

        elif guess > real:
            message = "Too High"

        else:
            message = f"🎉 Correct! The number was {real}."
            real = random.randint(1, 100)
            attempts = 10
            message += " New game started!"

        if attempts == 0 and guess != real:
            message = f"😢 Game Over! The number was {real}"
            real = random.randint(1, 100)
            attempts = 10
            message += " New game started!"

    return render_template(
        "index.html",
        result=message,
        attempts=attempts
    )


if __name__ == "__main__":
    app.run(debug=True)