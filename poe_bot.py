from flask import Flask, request, jsonify

app = Flask(__name__)

# 设置白名单用户 ID
ALLOWED_USERS = {
    "u-1234567890abcdef",  # 替换成你的 Poe 用户 ID
    "u-abcdef9876543210"
}

@app.route("/", methods=["POST"])
def handle_poe_request():
    data = request.json
    user_id = data.get("user_id")
    message = data.get("message")

    if user_id not in ALLOWED_USERS:
        return jsonify({
            "response": "🚫 抱歉，你没有权限访问这个机器人。"
        })

    return jsonify({
        "response": f"✅ 你好 {user_id}，你说的是：{message}"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)