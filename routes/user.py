from flask import Blueprint, render_template

main_bp = Blueprint(
    'main',
    __name__,
    url_prefix="/user"
)

@main_bp.route("/<int:id>") # просмотр пользователя
def view_user(id):
    user = User.query.get(id)
    return render_template("view-user.html", user = user)

@main_bp.route("/create") # страница создания пользователя
def create_user():
    return render_template("create-user.html")


@main_bp.route("/create", methods=["POST"]) # редактирование пользователя
def create_user_post():
    name = request.form["first-name"]
    user = User(name = name)
    db.session.add(user)
    db.session.commit()
    return redirect(f"/user/{user.id}", code=302)


@main_bp.route("/update/<int:id>") 
def update_user(id):
    user = User.query.get(id)
    return render_template("update-user.html", user = user)

@main_bp.route('/update/<int:id>', methods = ['POST'])
def update_user_post(id):
    user = User.query.get(id)
    name = request.form["first-name"]
    User.query.filter_by(id=id).update({
        "name": name,
    })
    db.session.commit()
    return redirect(f"/{id}", code=302)