import os
from threading import Thread
from flask import Flask
import scratchattach as sa

# --- 1. Renderのスリープ防止用の簡易Webサーバー ---
app = Flask('')

@app.route('/')
def home():
    return "Scratch Server is Running!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# --- 2. Scratchとの通信処理 ---
# パスワード等はRenderの画面側で安全に設定します
USERNAME = os.environ.get("SCRATCH_USER")
PASSWORD = os.environ.get("SCRATCH_PASS")
PROJECT_ID = "ここに作品のIDを入れる"

session = sa.login(USERNAME, PASSWORD)
cloud = session.connect_cloud(PROJECT_ID)
client = cloud.requests()

@client.request
def get_follower(target_user):
    # 例：指定されたユーザーのフォロワー数を返す処理
    user = sa.get_user(target_user)
    return user.follower_count()

@client.event
def on_ready():
    print("Scratch接続完了！")

# --- 3. 両方を同時にスタート ---
if __name__ == "__main__":
    t = Thread(target=run_web)
    t.start()
    client.start()
