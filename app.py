from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy 
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///mytasks.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Mytasks(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"{self.sno} - {self.title}"

@app.route('/')
def hello_world():
    mytasks = Mytasks(title="First Task", desc="Work related")
    db.session.add(mytasks)
    db.session.commit()
    allTasks = Mytasks.query.all()
    print(allTasks)
    return render_template('index.html', allTasks=allTasks)

@app.route('/show')
def show():
    allTasks = Mytasks.query.all()
    print(allTasks)
    return 'This is the home page'

if __name__ == '__main__':
    app.run(debug=True)