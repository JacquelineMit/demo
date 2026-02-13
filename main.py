from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__) # создали приложение, но не запустили

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///example.db'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=False, nullable=False)
with app.app_context():
    db.create_all()
    db.session.commit()


@app.route("/") # маршрут для главной страницы
def index():
    return render_template("index.html", title="Заголовк", content = "Конец")

@app.route("/about") # маршрут для обо мне страницы
def about():
    return "Другой текст"

@app.route("/user/<int:id>") # просмотр пользователя
def view_user(id):
    user = User.query.get(id)
    return render_template("view-user.html", user = user)

@app.route("/user/create") # страница создания пользователя
def create_user():
    return render_template("create-user.html")


@app.route("/user/create", methods=["POST"]) # редактирование пользователя
def create_user_post():
    name = request.form["first-name"]
    user = User(name = name)
    db.session.add(user)
    db.session.commit()
    return redirect(f"/user/{user.id}", code=302)


@app.route("/user/update/<int:id>") 
def update_user(id):
    user = User.query.get(id)
    return render_template("update-user.html", user = user)

@app.route('/user/update/<int:id>', methods = ['POST'])
def update_user_post(id):
    user = User.query.get(id)
    name = request.form["first-name"]
    User.query.filter_by(id=id).update({
        "name": name,
    })
    db.session.commit()
    return redirect(f"/user/{id}", code=302)

if (__name__ == '__main__'):
    app.run() # заупстили сервер

