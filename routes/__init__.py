from .about import about_bp
from .index import index_bp
from .user import user_bp


def register_blueprints(app):
    app.register_blueprint(index_bp)
    app.register_blueprint(about_bp)
    app.register_blueprint(user_bp)
