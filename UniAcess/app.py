from flask import Flask, render_template

app = Flask(__name__)

# Página inicial
@app.route('/')
def index():
    noticias = [
        "Nova rampa instalada no centro",
        "Denúncia atendida na zona norte", 
        "Prefeitura inicia projeto de acessibilidade"
    ]
    return render_template('index.html', noticias=noticias)

# Login
@app.route('/login')
def login():
    return render_template('login.html')

# Cadastro 
@app.route('/cadastro') 
def cadastro():
    return render_template('cadastro.html')

# Denúncia 
@app.route('/denuncia') 
def denuncia():
    categorias = [ 
        "Falta de rampa", 
        "Calçada quebrada", 
        "Banheiro inacessível", 
        "Sem sinalização" 
    ] 
    return render_template('denuncia.html', categorias=categorias)

# Lista de denúncias
@app.route('/denuncias') 
def denuncias():
    lista = [ 
        {"titulo": "Calçada quebrada", "status": "Em análise"}, 
        {"titulo": "Sem elevador", "status": "Resolvido"}, 
        {"titulo": "Rampa bloqueada", "status": "Pendente"} 
    ] 
    return render_template('denuncias.html', lista=lista)

# Status 
@app.route('/status') 
def status():
    return render_template('status.html')

# Contato 
@app.route('/contato') 
def contato():
    return render_template('contato.html')

# Admin 
@app.route('/admin') 
def admin():
    usuarios = 120 
    denuncias = 54 
    
    if denuncias > 50: 
        alerta = "Muitas denúncias cadastradas!" 
    else: 
        alerta = "Sistema normal." 
        return render_template( 
            'admin.html', 
            usuarios=usuarios, 
            denuncias=denuncias, 
            alerta=alerta
        )

# Email 
@app.route('/email') 
def email():
    return render_template('email.html') 
if __name__ == '__main__': 
    app.run(debug=True)