
from flask import Flask, render_template, jsonify, request, abort

app = Flask(__name__)

games = [
    {
        "id": 1,
        "name": "Genshin Impact",
        "category": "Action RPG",
        "platform": "PC, PlayStation, Android, iOS",
        "developer": "HoYoverse",
        "release": "September 28, 2020",
        "genre": "Action RPG, Open World",
        "mode": "Single-player, Co-op",
        "description": "Step into a vast magical world of adventures. Explore the beautiful world of Teyvat in Genshin Impact. Meet unique characters, discover hidden secrets, fight powerful enemies and uncover the mysteries of the seven nations.",
        "features": [
            "Explore a massive open world",
            "Collect and upgrade characters",
            "Elemental combat system",
            "Discover different regions and stories"
        ],
        "download_url": "https://genshin.hoyoverse.com/en/",
        "image": "/static/images/Genshin.png"
    },

    {
        "id": 2,
        "name": "Minecraft",
        "category": "Sandbox, Survival",
        "platform": "PC, PlayStation, Xbox, Mobile",
        "developer": "Mojang Studios",
        "release": "November 18, 2011",
        "genre": "Sandbox, Survival",
        "mode": "Single-player, Multiplayer",
        "description": "Minecraft is a sandbox adventure game where players can build structures, explore different environments, collect resources and survive in an enormous block-based world.",
        "features": [
            "Build anything you can imagine",
            "Explore randomly generated worlds",
            "Craft tools and equipment",
            "Survival and Creative modes"
        ],
        "image": "https://www.minecraft.net/content/dam/minecraftnet/games/minecraft/key-art/NewKeyArt_Header.jpg?v=1721399004773"
    },

    {
        "id": 3,
        "name": "Cyberpunk 2077",
        "category": "Action RPG",
        "platform": "PC, PlayStation, Xbox",
        "developer": "CD Projekt Red",
        "release": "December 10, 2020",
        "genre": "Action RPG, Open World",
        "mode": "Single-player",
        "description": "Cyberpunk 2077 takes place in Night City, a futuristic metropolis. Play as V, a mercenary exploring a dangerous world filled with technology, corporations and unforgettable characters.",
        "features": [
            "Explore Night City",
            "Customize your character",
            "Complete story missions",
            "Experience futuristic combat"
        ],
        "download_url": "https://store.steampowered.com/app/1091500/Cyberpunk_2077/",
        "image": "https://cdn.akamai.steamstatic.com/steam/apps/1091500/library_hero.jpg"
    },

    {
        "id": 4,
        "name": "God of War",
        "category": "Action Adventure",
        "platform": "PC, PlayStation",
        "developer": "Santa Monica Studio",
        "release": "April 20, 2018",
        "genre": "Action Adventure",
        "mode": "Single-player",
        "description": "Join Kratos and his son Atreus on an unforgettable journey through the world of Norse mythology. Experience an emotional story, challenging battles and mysterious environments.",
        "features": [
            "Explore the Norse mythology world",
            "Experience an emotional story",
            "Fight powerful enemies",
            "Upgrade weapons and abilities"
        ],
        "download_url": "https://store.steampowered.com/app/1593500/God_of_War/",
        "image": "https://cdn.akamai.steamstatic.com/steam/apps/1593500/library_hero.jpg"
    },

    {
        "id": 5,
        "name": "Forza Horizon 5",
        "category": "Racing",
        "platform": "PC, Xbox",
        "developer": "Playground Games",
        "release": "November 9, 2021",
        "genre": "Racing, Open World",
        "mode": "Single-player, Multiplayer",
        "description": "Experience an open-world racing adventure set in a beautiful recreation of Mexico. Discover exciting events, collect cars and explore diverse landscapes.",
        "features": [
            "Explore an open-world environment",
            "Collect hundreds of cars",
            "Participate in racing events",
            "Play with other players"
        ],
        "image": "https://cdn.akamai.steamstatic.com/steam/apps/1551360/library_hero.jpg"
    }
]


@app.route("/")
def home():
    return render_template("index.html", games=games)


@app.route("/game/<int:game_id>")
def game_detail(game_id):

    game = next(
        (g for g in games if g["id"] == game_id),
        None
    )

    if game is None:
        abort(404)

    return render_template("game.html", game=game)


@app.route("/api/games")
def get_games():

    search = request.args.get("search", "").lower()

    filtered_games = [
        game for game in games
        if search in game["name"].lower()
    ]

    return jsonify(filtered_games)


import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )