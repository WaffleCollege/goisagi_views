# flaskからFlaskクラスをインポート
# flaskというライブラリ(道具箱的な)の中からFlaskというクラス(アプリを作るための便利道具セット)を取り出す
from flask import Flask, render_template

# テンプレートと静的ファイルの置き場所を定数に代入
TEMPLATE_PATH = 'templates'
STATIC_PATH = 'static'

#Flaskクラスのインスタンス(Flaskアプリケーションの本体)をつくって app 変数に入れている
#出来上がった「Webアプリの本体」を app という名前で保存
#Flaskのインスタンスを作るときにそれを利用してファイルパスを設定する
#Flaskは、templateというhtmlを置くフォルダとstaticというcssを置くフォルダを作る決まりがあるらしい
#そのフォルダのパスを指定している。初期設定でもtempatesとstaticという名前のフォルダになっているらしい
app = Flask(__name__, template_folder=TEMPLATE_PATH, static_folder=STATIC_PATH)

# /（ルート）にアクセスしたら次に書く関数(hello_world)を実行するという宣言
#"/" は「ホームページ（トップページ）」を表す
@app.route("/")
def home():
    return render_template('home.html')