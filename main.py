from flask import Flask

from extensions import db
from routes import register_blueprints
import models  # noqa: F401 - ensure models are imported before create_all


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///example.db"

    db.init_app(app)
    register_blueprints(app)

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run()
