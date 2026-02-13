@app.route("/") # маршрут для главной страницы
def index():
    return render_template("index.html", title="Заголовк", content = "Конец")