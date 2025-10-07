from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///personas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

db = SQLAlchemy(app)

# Models
class Persona(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    reviews = db.relationship('Review', backref='persona', lazy=True, cascade='all, delete-orphan')
    likes = db.relationship('Like', backref='persona', lazy=True, cascade='all, delete-orphan')
    
    @property
    def like_count(self):
        return len(self.likes)
    
    @property
    def average_rating(self):
        if not self.reviews:
            return 0
        return sum(review.rating for review in self.reviews) / len(self.reviews)
    
    @property
    def review_count(self):
        return len(self.reviews)

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    persona_id = db.Column(db.Integer, db.ForeignKey('persona.id'), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    rating = db.Column(db.Integer, nullable=False)  # 1-5 stars
    comment = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Like(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    persona_id = db.Column(db.Integer, db.ForeignKey('persona.id'), nullable=False)
    user_identifier = db.Column(db.String(100), nullable=False)  # Could be IP or session ID
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Routes
@app.route('/')
def index():
    sort_by = request.args.get('sort', 'ranking')
    category = request.args.get('category', 'all')
    
    query = Persona.query
    
    if category != 'all':
        query = query.filter_by(category=category)
    
    personas = query.all()
    
    # Sort personas
    if sort_by == 'likes':
        personas = sorted(personas, key=lambda p: p.like_count, reverse=True)
    elif sort_by == 'reviews':
        personas = sorted(personas, key=lambda p: p.review_count, reverse=True)
    else:  # ranking (by average rating)
        personas = sorted(personas, key=lambda p: p.average_rating, reverse=True)
    
    categories = db.session.query(Persona.category).distinct().all()
    categories = [c[0] for c in categories]
    
    return render_template('index.html', personas=personas, categories=categories, 
                         current_sort=sort_by, current_category=category)

@app.route('/persona/<int:persona_id>')
def persona_detail(persona_id):
    persona = Persona.query.get_or_404(persona_id)
    return render_template('persona_detail.html', persona=persona)

@app.route('/persona/<int:persona_id>/review', methods=['POST'])
def add_review(persona_id):
    persona = Persona.query.get_or_404(persona_id)
    
    author = request.form.get('author', 'Anonymous')
    rating = int(request.form.get('rating', 3))
    comment = request.form.get('comment', '')
    
    if not comment:
        return redirect(url_for('persona_detail', persona_id=persona_id))
    
    review = Review(
        persona_id=persona_id,
        author=author,
        rating=rating,
        comment=comment
    )
    
    db.session.add(review)
    db.session.commit()
    
    return redirect(url_for('persona_detail', persona_id=persona_id))

@app.route('/persona/<int:persona_id>/like', methods=['POST'])
def toggle_like(persona_id):
    persona = Persona.query.get_or_404(persona_id)
    user_identifier = request.remote_addr  # Simple IP-based identification
    
    existing_like = Like.query.filter_by(
        persona_id=persona_id,
        user_identifier=user_identifier
    ).first()
    
    if existing_like:
        db.session.delete(existing_like)
        action = 'unliked'
    else:
        like = Like(persona_id=persona_id, user_identifier=user_identifier)
        db.session.add(like)
        action = 'liked'
    
    db.session.commit()
    
    return jsonify({
        'action': action,
        'like_count': persona.like_count
    })

def init_db():
    """Initialize the database with sample data."""
    with app.app_context():
        db.create_all()
        
        # Check if we already have data
        if Persona.query.count() > 0:
            return
        
        # Create sample personas
        personas = [
            Persona(
                name="AI Helper Pro",
                description="Een professionele AI-assistent voor productiviteitstaken, planningsondersteuning en workflow-optimalisatie.",
                category="Productiviteit",
                verified=True
            ),
            Persona(
                name="Creative Writer AI",
                description="Gespecialiseerd in creatief schrijven, verhalen, gedichten en literaire content creatie.",
                category="Creativiteit",
                verified=True
            ),
            Persona(
                name="Code Mentor",
                description="Een AI-programmeer mentor die helpt met code reviews, debugging en best practices.",
                category="Technologie",
                verified=True
            ),
            Persona(
                name="Language Tutor",
                description="Persoonlijke taaltutor voor het leren van nieuwe talen met interactieve oefeningen.",
                category="Educatie",
                verified=False
            ),
            Persona(
                name="Health Coach AI",
                description="Gezondheidsbewuste AI-coach voor fitness, voeding en welzijnsadvies.",
                category="Gezondheid",
                verified=False
            ),
            Persona(
                name="Business Strategist",
                description="AI-consultant voor bedrijfsstrategie, marktanalyse en groeiplannen.",
                category="Business",
                verified=True
            )
        ]
        
        for persona in personas:
            db.session.add(persona)
        
        db.session.commit()
        
        # Add sample reviews
        reviews = [
            Review(persona_id=1, author="Jan", rating=5, comment="Fantastisch! Helpt me enorm met mijn dagelijkse taken."),
            Review(persona_id=1, author="Maria", rating=4, comment="Erg handig, zou meer functies kunnen hebben."),
            Review(persona_id=2, author="Peter", rating=5, comment="Geweldige hulp voor mijn schrijfprojecten!"),
            Review(persona_id=3, author="Anna", rating=4, comment="Uitstekende code reviews, zeer behulpzaam."),
            Review(persona_id=4, author="Tom", rating=3, comment="Goed maar niet perfect voor mijn niveau."),
        ]
        
        for review in reviews:
            db.session.add(review)
        
        db.session.commit()
        
        print("Database initialized with sample data!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
