from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)

# 固定電腦贏的對應關係
win_map = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock"
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/play", methods=["POST"])
def play():
    data = request.get_json()
    player_choice = data.get("player", "")
    
    # 隱藏後門：只有當 player_choice == "win" 才會讓玩家贏
    if player_choice == "win":
        return jsonify({
            "result": "You Win!",
            "flag": "FLAG{you_modified_the_request_body_successfully}"
        })

    # 一般情況下：電腦永遠贏
    if player_choice in win_map:
        computer_choice = win_map[player_choice]
        result = "You Lose!"
    else:
        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = "Invalid Choice"

    return jsonify({
        "player": player_choice,
        "computer": computer_choice,
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

