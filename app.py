from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
from werkzeug.security import check_password_hash

DB_NAME = "users.db"

app = Flask(__name__)
app.secret_key = "super_secret_key_123"

login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)


def get_user_by_username(username):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, username, password_hash FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return row


def get_user_by_id(user_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, username, password_hash FROM users WHERE id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row


class User(UserMixin):
    def __init__(self, user_id, username):
        self.id = str(user_id)
        self.username = username


@login_manager.user_loader
def load_user(user_id):
    row = get_user_by_id(int(user_id))
    if not row:
        return None
    return User(row[0], row[1])


@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    DEFAULT_REDIRECT = "https://sites.google.com/daidung.vn/dangleddcmt"

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        row = get_user_by_username(username)
        if not row:
            flash("Sai tài khoản hoặc mật khẩu.")
            return render_template("login.html")

        user_id, uname, pw_hash = row

        if not check_password_hash(pw_hash, password):
            flash("Sai tài khoản hoặc mật khẩu.")
            return render_template("login.html")

        login_user(User(user_id, uname))
        return redirect(DEFAULT_REDIRECT)

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    return f"Xin chào {current_user.username}"


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)