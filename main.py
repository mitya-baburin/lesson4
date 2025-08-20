from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Конфигурация базы данных
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Модель Notes с полем subtitle
class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    subtitle = db.Column(db.String(255))
    text = db.Column(db.Text, nullable=False)

# Создаём таблицы (запускать один раз при настройке)
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/diary', methods=['GET', 'POST'])
def diary():
    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form.get('subtitle')  # необязательное поле
        text = request.form['content']
        new_note = Notes(title=title, subtitle=subtitle, text=text)
        db.session.add(new_note)
        db.session.commit()
        return redirect(url_for('diary'))
    entries = Notes.query.all()
    return render_template('notes.html', entries=entries)

if __name__ == '__main__':
    app.run(debug=True)