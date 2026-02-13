from .users import user_bp

def register_routes(app):
    app.register_blueprint(users_bp)
    