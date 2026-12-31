from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MBの制限
app.static_folder = ''
app.static_url_path = ''

db = SQLAlchemy(app)

# データベースモデル
class Creature(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    species = db.Column(db.String(100))
    posts = db.relationship('Post', backref='creature', lazy=True)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(100))
    species_name = db.Column(db.String(100))  # 追加
    image_path = db.Column(db.String(200))     # 追加
    date_posted = db.Column(db.DateTime, default=datetime.now)
    user_id = db.Column(db.Integer, default=1)
    creature_id = db.Column(db.Integer, db.ForeignKey('creature.id'), nullable=False)

# 初期データ投入用
with app.app_context():
    db.create_all()
    # 必要に応じて初期データ投入ロジックをここに記述
    # 現状は既存のデータがあることを前提とするか、再度実行を検討

@app.route('/')
def index():
    posts = Post.query.order_by(Post.date_posted.desc()).all()
    return render_template('home.html', posts=posts)

@app.route('/post', methods=['GET', 'POST'])
def post_creature():
    if request.method == 'POST':
        content = request.form.get('content')
        location = request.form.get('location')
        species_name = request.form.get('species_name')
        
        # 投稿する生物を取得（簡易的に最初の1件を紐付けるか、選択肢を出す設計にする）
        creature = Creature.query.first()
        if not creature:
            # 登録がない場合はとりあえず仮で作成
            creature = Creature(name="不明", species="不明")
            db.session.add(creature)
            db.session.commit()
        
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file.filename != '':
                filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
                # os.path.join の結果をファイルパスとして保存
                image_path = filename
                file.save(image_path)

        new_post = Post(
            content=content,
            location=location,
            species_name=species_name,
            image_path=image_path,
            creature_id=creature.id
        )
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for("index"))

    return render_template('post_form.html')

@app.route('/mypage')
def mypage():
    # ユーザーID 1 の投稿を表示（簡易）
    posts = Post.query.filter_by(user_id=1).all()
    return render_template('mypage.html', posts=posts)

@app.route('/post/<int:post_id>')
def detail(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('detail.html', post=post)

@app.route('/species')
def species_list():
    posts = Post.query.order_by(Post.date_posted.desc()).all()
    # 投稿がある種のみを取得する
    creatures = db.session.query(Creature).join(Post).distinct().all()
    return render_template('species_list.html', creatures=creatures, posts=posts)

def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('detail.html', post=post)

@app.route('/post/delete/<int:post_id>', methods=['POST'])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    return redirect(url_for("mypage"))

if __name__ == '__main__':
    app.run(debug=True)
