from flask import Flask, render_template
from routes.usuarios import usuarios_bp
from routes.categorias import categorias_bp
from routes.tarefas import tarefas_bp

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

app.register_blueprint(usuarios_bp)
app.register_blueprint(categorias_bp)
app.register_blueprint(tarefas_bp)

if __name__ == '__main__':
    app.run(port=5000, debug=True)