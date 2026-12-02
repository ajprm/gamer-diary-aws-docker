from flask import Flask, render_template, request, jsonify
import requests
import os
app = Flask(__name__)
# Backend address: the private IP of the backend EC2 instance in AWS,
# or the docker-compose service name when running locally
BACKEND_URL = os.environ.get('BACKEND_URL', 'http://backend:25000')

@app.route('/')
def index():
    return render_template('index.html')


# --- NOVAS ROTAS DE PROXY ---

# Rota de proxy para buscar o catálogo de jogos
@app.route('/api/proxy/games', methods=['GET'])
def proxy_games():
    try:
        # O servidor frontend faz a chamada para o backend
        response = requests.get(f"{BACKEND_URL}/api/games")
        response.raise_for_status() # Lança um erro se a resposta não for 200 OK
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        # Retorna um erro claro se o backend não puder ser contatado
        return jsonify({"error": str(e)}), 502

# Rota de proxy para buscar e salvar as reviews
@app.route('/api/proxy/reviews', methods=['GET', 'POST'])
def proxy_reviews():
    try:
        if request.method == 'GET':
            response = requests.get(f"{BACKEND_URL}/api/reviews")
            response.raise_for_status()
            return jsonify(response.json())

        elif request.method == 'POST':
            response = requests.post(f"{BACKEND_URL}/api/reviews", json=request.json)
            response.raise_for_status()
            return jsonify(response.json())

    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 502

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
