from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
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
    date_posted = db.Column(db.DateTime, default=datetime.now)
    user_id = db.Column(db.Integer, default=1) # 最初は簡易的に1固定
    creature_id = db.Column(db.Integer, db.ForeignKey('creature.id'), nullable=False)

# 初期データ投入用
with app.app_context():
    db.create_all()
    if not Creature.query.first():
        sample = Creature(name="シマエナガ", species="鳥類")
        db.session.add(sample)
        db.session.commit()

@app.route('/')
def index():
    creatures = Creature.query.all()
    return render_template('home.html', creatures=creatures)

@app.route('/post/<int:creature_id>', methods=['GET', 'POST'])
def post_creature(creature_id):
    creature = Creature.query.get_or_404(creature_id)
    if request.method == 'POST':
        content = request.form.get('content')
        location = request.form.get('location')
        new_post = Post(content=content, location=location, creature_id=creature.id)
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('post_form.html', creature=creature)

@app.route('/mypage')
def mypage():
    # 全ユーザーの投稿を表示（簡易版）
    posts = Post.query.all()
    return render_template('mypage.html', posts=posts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
