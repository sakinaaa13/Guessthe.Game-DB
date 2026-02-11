from flask import Flask, render_template, request, session, redirect
import db

app = Flask(__name__)
app.secret_key = "gtg"


# ==============================
# HOME
# ==============================
@app.route("/")
def Home():
    guessData = db.GetAllGuesses()
    return render_template("index.html", guesses=guessData)


# ==============================
# LOGIN
# ==============================
@app.route("/login", methods=["GET", "POST"])
def Login():
    # If already logged in, go home
    if session.get("username") is not None:
        return redirect("/")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = db.CheckLogin(username, password)

        if user:
            session["id"] = user["id"]
            session["username"] = user["username"]
            return redirect("/")

        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    return render_template("login.html")


# ==============================
# REGISTER
# ==============================
@app.route("/register", methods=["GET", "POST"])
def Register():
    # If already logged in, go home
    if session.get("username") is not None:
        return redirect("/")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if db.RegisterUser(username, password):
            return redirect("/login")

        return render_template(
            "register.html",
            error="Username already exists"
        )

    return render_template("register.html")


# ==============================
# LOGOUT
# ==============================
@app.route("/logout")
def Logout():
    session.clear()
    return redirect("/")


# ==============================
# ADD GUESS (SECURED)
# ==============================
@app.route("/add", methods=["GET", "POST"])
def Add():
    # 🔒 Check if they are logged in
    if session.get("username") is None:
        return redirect("/")

    # Did they submit the form?
    if request.method == "POST":
        user_id = session["id"]
        date = request.form["date"]
        game = request.form["game"]
        score = request.form["score"]

        db.AddGuess(user_id, date, game, score)
        return redirect("/")

    return render_template("add.html")


# ==============================
# RUN APP
# ==============================
if __name__ == "__main__":
    app.run(debug=True, port=5000)