from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        email = request.form.get("email", "")
        firstname = request.form.get("firstname", "")
        lastname = request.form.get("lastname", "")
        # chuyển sang trang result qua query string (đơn giản)
        return redirect(url_for("result", email=email, firstname=firstname, lastname=lastname))
    return render_template("index.html")

@app.route("/result")
def result():
    email = request.args.get("email", "")
    firstname = request.args.get("firstname", "")
    lastname = request.args.get("lastname", "")
    return render_template("result.html", email=email, firstname=firstname, lastname=lastname)

if __name__ == "__main__":
    app.run(debug=True)
