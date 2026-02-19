from flask import Blueprint, redirect, render_template, request

from extensions import db
from models import User


user_bp = Blueprint("user", __name__, url_prefix="/user")


@user_bp.route("/<int:id>")
def view_user(id):
    user = User.query.get(id)
    return render_template("view-user.html", user=user)


@user_bp.route("/create")
def create_user():
    return render_template("create-user.html")


@user_bp.route("/create", methods=["POST"])
def create_user_post():
    name = request.form["first-name"]
    user = User(name=name)
    db.session.add(user)
    db.session.commit()
    return redirect(f"/user/{user.id}", code=302)


@user_bp.route("/update/<int:id>")
def update_user(id):
    user = User.query.get(id)
    return render_template("update-user.html", user=user)


@user_bp.route("/update/<int:id>", methods=["POST"])
def update_user_post(id):
    name = request.form["first-name"]
    User.query.filter_by(id=id).update({"name": name})
    db.session.commit()
    return redirect(f"/user/{id}", code=302)
