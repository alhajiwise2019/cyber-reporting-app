Python 3.13.13 (tags/v3.13.13:01104ce, Apr  7 2026, 19:25:48) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = 'uploads'

db = SQLAlchemy(app)

# Database Model
class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    contact = db.Column(db.String(100))
    report_type = db.Column(db.String(50))
    description = db.Column(db.Text)
    link = db.Column(db.String(200))
    file = db.Column(db.String(200))
    status = db.Column(db.String(50), default="Pending")

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Submit Report
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    contact = request.form['contact']
    report_type = request.form['type']
    description = request.form['description']
    link = request.form['link']

    file = request.files['file']
...     filename = ""
... 
...     if file:
...         filename = file.filename
...         file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
... 
...     new_report = Report(
...         name=name,
...         contact=contact,
...         report_type=report_type,
...         description=description,
...         link=link,
...         file=filename
...     )
... 
...     db.session.add(new_report)
...     db.session.commit()
... 
...     return redirect('/')
... 
... # Admin Dashboard
... @app.route('/admin')
... def admin():
...     reports = Report.query.all()
...     return render_template('admin.html', reports=reports)
... 
... # Update Status
... @app.route('/update/<int:id>')
... def update(id):
...     report = Report.query.get(id)
...     report.status = "Resolved"
...     db.session.commit()
...     return redirect('/admin')
... 
... # Run App
... if __name__ == '__main__':
...     if not os.path.exists('database.db'):
...         with app.app_context():
...             db.create_all()
                import os
                app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
