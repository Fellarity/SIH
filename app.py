import os
import csv
import io 
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'a_really_secret_key_that_you_should_change'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)
    skills = db.Column(db.String(200), nullable=True, default='')
    sector = db.Column(db.String(80), nullable=True, default='IT')
    location = db.Column(db.String(80), nullable=True, default='Delhi')
    def set_password(self, password): self.password_hash = generate_password_hash(password)
    def check_password(self, password): return check_password_hash(self.password_hash, password)

class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    sector = db.Column(db.String(80), nullable=False)
    location = db.Column(db.String(80), nullable=False)
    skills = db.Column(db.String(200), nullable=False)

def calculate_score(internship, user_profile):
    score = 0
    user_skills = [skill.strip().lower() for skill in user_profile['skills']]
    internship_skills = [s.strip().lower() for s in internship.skills.split(',')]
    for skill in user_skills:
        if skill in internship_skills: score += 10
    if user_profile['sector'].lower() == internship.sector.lower(): score += 5
    if user_profile['location'].lower() == internship.location.lower(): score += 3
    return score

@app.route('/add_internship', methods=['GET', 'POST'])
def add_internship():
    if not session.get('is_admin'):
        flash('You do not have permission to access this page.', 'danger')
        return redirect(url_for('home'))

    if request.method == 'POST':

        if 'internship_csv' in request.files:
            file = request.files['internship_csv']
    
            if file.filename == '':
                flash('No selected file', 'warning')
                return redirect(request.url)

            if file and file.filename.endswith('.csv'):
                try:
                    stream = io.StringIO(file.stream.read().decode("UTF8"), newline=None)
                    csv_reader = csv.DictReader(stream)
                    count = 0
                    for row in csv_reader:
                        internship = Internship(
                            title=row['title'],
                            sector=row['sector'],
                            location=row['location'],
                            skills=row['skills']
                        )
                        db.session.add(internship)
                        count += 1
                    db.session.commit()
                    flash(f'Successfully imported {count} internships from CSV!', 'success')
                except Exception as e:
                    db.session.rollback()
                    flash(f'An error occurred: {e}', 'danger')
                
                return redirect(url_for('add_internship'))

        elif 'title' in request.form:
            title = request.form['title']
            new_internship = Internship(
                title=title,
                sector=request.form['sector'],
                location=request.form['location'],
                skills=request.form['skills']
            )
            db.session.add(new_internship)
            db.session.commit()
            flash(f'Internship "{title}" has been added successfully!', 'success')
            return redirect(url_for('add_internship'))

    return render_template('add_internship.html')

@app.route('/')
def home():
    if 'user_id' not in session: return redirect(url_for('login'))
    user = db.session.get(User, session['user_id'])
    return render_template('index.html', user=user)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'danger')
            return redirect(url_for('register'))
        new_user = User(username=username)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and user.check_password(request.form['password']):
            session['user_id'] = user.id
            session['is_admin'] = user.is_admin
            flash('Logged in successfully!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('is_admin', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/recommend', methods=['POST'])
def recommend():
    if 'user_id' not in session: return redirect(url_for('login'))
    user = db.session.get(User, session['user_id'])
    user.skills = request.form['skills']
    user.sector = request.form['sector']
    user.location = request.form['location']
    db.session.commit()
    user_profile = {'skills': user.skills.split(','), 'sector': user.sector, 'location': user.location}
    all_internships = Internship.query.all()
    scored_internships = []
    for internship in all_internships:
        score = calculate_score(internship, user_profile)
        if score > 0: scored_internships.append({'internship': internship, 'score': score})
    recommendations = sorted(scored_internships, key=lambda x: x['score'], reverse=True)
    return render_template('results.html', recommendations=recommendations[:5])

def populate_database():
    pass 

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        populate_database()
    app.run(debug=True)