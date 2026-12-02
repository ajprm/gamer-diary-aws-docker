from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Nossa "base de dados" em memória, agora com IMAGENS e mais detalhes!
CATALOG_GAMES = [
    {"id": 1, "titulo": "The Witcher 3: Wild Hunt", "plataforma": "PC", "genero": "RPG de Ação", "tags": ["Singleplayer", "Mundo Aberto", "Fantasia"], "imagem": "https://upload.wikimedia.org/wikipedia/en/0/0c/Witcher_3_cover_art.jpg"},
    {"id": 2, "titulo": "Red Dead Redemption 2", "plataforma": "PlayStation 5", "genero": "Ação-Aventura", "tags": ["Singleplayer", "Multiplayer", "Faroeste", "Mundo Aberto"], "imagem": "https://upload.wikimedia.org/wikipedia/en/4/44/Red_Dead_Redemption_II.jpg"},
    {"id": 3, "titulo": "The Legend of Zelda: Tears of the Kingdom", "plataforma": "Switch", "genero": "Ação-Aventura", "tags": ["Singleplayer", "Mundo Aberto", "Fantasia", "Exploração"], "imagem": "https://upload.wikimedia.org/wikipedia/pt/2/25/Zelda_TotK_capa.jpg"},
    {"id": 4, "titulo": "Baldur's Gate 3", "plataforma": "PC", "genero": "RPG Tático", "tags": ["Singleplayer", "Multiplayer", "Fantasia", "Escolhas"], "imagem": "https://upload.wikimedia.org/wikipedia/en/1/12/Baldur%27s_Gate_3_cover_art.jpg"},
    {"id": 5, "titulo": "God of War Ragnarök", "plataforma": "PlayStation 5", "genero": "Ação-Aventura", "tags": ["Singleplayer", "Mitologia", "Combate"], "imagem": "https://upload.wikimedia.org/wikipedia/en/e/ee/God_of_War_Ragnar%C3%B6k_cover.jpg"},
    {"id": 6, "titulo": "Stardew Valley", "plataforma": "PC", "genero": "Simulação", "tags": ["Singleplayer", "Relaxante", "Fazenda", "Pixel Art"], "imagem": "https://upload.wikimedia.org/wikipedia/en/f/fd/Logo_of_Stardew_Valley.png"},
    {"id": 7, "titulo": "Cyberpunk 2077", "plataforma": "Xbox Series X", "genero": "RPG de Ação", "tags": ["Singleplayer", "Mundo Aberto", "Ficção Científica", "Futurista"], "imagem": "https://upload.wikimedia.org/wikipedia/en/9/9f/Cyberpunk_2077_box_art.jpg"},
    {"id": 8, "titulo": "Hades", "plataforma": "PC", "genero": "Roguelike", "tags": ["Singleplayer", "Ação", "Mitologia", "Indie"], "imagem": "https://upload.wikimedia.org/wikipedia/en/c/cc/Hades_cover_art.jpg"},
    {"id": 9, "titulo": "Celeste", "plataforma": "Switch", "genero": "Plataforma", "tags": ["Singleplayer", "Indie", "Desafiador", "Pixel Art"], "imagem": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0f/Celeste_box_art_full.png/800px-Celeste_box_art_full.png"},
    {"id": 10, "titulo": "Counter-Strike 2", "plataforma": "PC", "genero": "FPS Tático", "tags": ["Multiplayer", "Competitivo", "Ação"], "imagem": "https://upload.wikimedia.org/wikipedia/en/f/f2/CS2_Cover_Art.jpg"},
    {"id": 11, "titulo": "Elden Ring", "plataforma": "PC", "genero": "RPG de Ação", "tags": ["Singleplayer", "Multiplayer", "Mundo Aberto", "Fantasia Sombria"], "imagem": "https://upload.wikimedia.org/wikipedia/pt/0/0d/Elden_Ring_capa.jpg"},
    {"id": 12, "titulo": "Resident Evil 4 Remake", "plataforma": "PlayStation 5", "genero": "Survival Horror", "tags": ["Singleplayer", "Terror", "Ação", "Zumbis"], "imagem": "https://upload.wikimedia.org/wikipedia/pt/3/30/Resident_Evil_4_%28remake%29.png"},
    {"id": 13, "titulo": "Minecraft", "plataforma": "Multiplataforma", "genero": "Sandbox", "tags": ["Singleplayer", "Multiplayer", "Criatividade", "Aventura"], "imagem": "https://upload.wikimedia.org/wikipedia/pt/9/9c/Minecraft_capa.png"},
    {"id": 14, "titulo": "Valorant", "plataforma": "PC", "genero": "FPS Tático", "tags": ["Multiplayer", "Competitivo", "E-sports"], "imagem": "https://upload.wikimedia.org/wikipedia/en/b/ba/Valorant_cover.jpg"},
    {"id": 15, "titulo": "Lethal Company", "plataforma": "PC", "genero": "Survival Horror", "tags": ["Multiplayer", "Cooperativo", "Indie", "Terror"], "imagem": "https://upload.wikimedia.org/wikipedia/ru/f/fd/Lethal_Company_cover.jpg"},
]
# DADO 2: Suas reviews. Começa vazio e será preenchido.
# A chave será o 'id' do jogo.
USER_REVIEWS = {}

# Rota para obter o CATÁLOGO de jogos
@app.route('/api/games', methods=['GET'])
def get_catalog():
    return jsonify(CATALOG_GAMES)

# Rota para obter TODAS as suas REVIEWS
@app.route('/api/reviews', methods=['GET'])
def get_reviews():
    return jsonify(USER_REVIEWS)

# Rota para ADICIONAR ou ATUALIZAR uma review
@app.route('/api/reviews', methods=['POST'])
def post_review():
    review_data = request.json
    game_id = str(review_data.get('game_id')) # Converte para string para ser uma chave JSON válida

    if not game_id:
        return jsonify({"message": "ID do jogo é obrigatório."}), 400

    USER_REVIEWS[game_id] = {
        "rating": review_data.get('rating'),
        "text": review_data.get('text')
    }
    return jsonify({"message": "Review salva com sucesso!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=25000)