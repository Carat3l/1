from flask import Flask, redirect, render_template, request, url_for
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from jobs import Jobs
from users import SqlAlchemyBase


app = Flask(__name__)
app.config["SECRET_KEY"] = "yandexlyceum_secret_key"


@app.route("/")
def index():
    return redirect(url_for("works_log"))


@app.route("/works")
def works_log():
    engine = create_engine("sqlite:///mars_explorer.db")
    Session = sessionmaker(bind=engine)
    session = Session()

    SqlAlchemyBase.metadata.create_all(engine)

    jobs = session.query(Jobs).all()
    return render_template("works.html", jobs=jobs, title="Works log")


@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        password = request.form.get("password", "")
        password_again = request.form.get("password_again", "")
        if password != password_again:
            message = "Passwords must match"
        else:
            message = "Success"
    return render_template("register.html", title="Registration", message=message)


if __name__ == "__main__":
    app.run(port=5000, host="127.0.0.1")
