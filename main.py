import os
from threading import Thread
from flask import Flask
import scratchattach as sa

# --- 1. Renderスリープ防止用の簡易Webサーバー ---
app = Flask('')

@app.route('/')
def home():
    return "Server is running!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

# --- 2. Scratchログインと接続 ---
USERNAME = os.environ.get("SCRATCH_USER")
PASSWORD = os.environ.get("SCRATCH_PASS")
PROJECT_ID = "ここに作品のIDを入れる"  # 例: "123456789"

session = sa.login(USERNAME, PASSWORD)
cloud = session.connect_cloud(PROJECT_ID)
client = cloud.requests()

# --- 3. 全作品の合計♡と☆を取得して返す処理 ---
@client.request
def get_total_stats(target_username):
    print(f"リクエスト受信: ユーザー {target_username}")
    
    # ユーザー情報を取得し、全作品の統計データを読み込む
    user = sa.get_user(target_username)
    stats = user.stats()
    
    # [合計♡の数, 合計☆の数] をリストにしてScratchへ返す
    return [stats['loves'], stats['favorites']]

@client.event
def on_ready():
    print("サーバー起動完了！リクエスト待機中...")

# --- 4. 起動 ---
if __name__ == "__main__":
    t = Thread(target=run_web)
    t.start()
    client.start()
