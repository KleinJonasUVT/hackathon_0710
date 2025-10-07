# AI Persona Platform

Een platform waar gebruikers AI-persona's kunnen ontdekken, beoordelen en personaliseren.

## Functies

- **Ontdekken**: Browse door verschillende AI-persona's met categorisatie
- **Beoordelen**: Bekijk rankings, likes en reviews van andere gebruikers
- **Personaliseren**: Like je favoriete persona's en schrijf reviews
- **Verificatiestatus**: Zie welke persona's geverifieerd zijn
- **Filtering & Sortering**: Sorteer op ranking, likes of aantal reviews
- **Categorieën**: Filter persona's op categorie (Productiviteit, Creativiteit, Technologie, etc.)

## Installatie

1. Clone de repository:
```bash
git clone https://github.com/KleinJonasUVT/hackathon_0710.git
cd hackathon_0710
```

2. Installeer de dependencies:
```bash
pip install -r requirements.txt
```

3. Start de applicatie:
```bash
python app.py
```

4. Open je browser en ga naar: `http://localhost:5000`

## Gebruik

### Overzichtspagina
- Bekijk alle beschikbare AI-persona's
- Sorteer op ranking (gemiddelde rating), likes of aantal reviews
- Filter op categorie
- Zie in één oogopslag de rating, likes en reviews van elke persona
- Geverifieerde persona's hebben een groen vinkje

### Detailpagina
- Bekijk gedetailleerde informatie over een persona
- Zie de gemiddelde rating, totaal aantal likes en reviews
- Like of unlike een persona
- Lees alle reviews
- Schrijf je eigen review met rating (1-5 sterren) en commentaar

## Technologie Stack

- **Backend**: Flask (Python)
- **Database**: SQLite met SQLAlchemy ORM
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS met gradient design

## Database Schema

### Persona
- id (Primary Key)
- name (String)
- description (Text)
- category (String)
- verified (Boolean)
- created_at (DateTime)

### Review
- id (Primary Key)
- persona_id (Foreign Key)
- author (String)
- rating (Integer, 1-5)
- comment (Text)
- created_at (DateTime)

### Like
- id (Primary Key)
- persona_id (Foreign Key)
- user_identifier (String - IP address)
- created_at (DateTime)

## Features Overzicht

✅ AI-persona overzicht met grid layout  
✅ Ranking systeem gebaseerd op gemiddelde rating  
✅ Like functionaliteit  
✅ Review systeem met ratings  
✅ Verificatiestatus indicator  
✅ Categorisatie en filtering  
✅ Sortering opties  
✅ Responsive design  
✅ Sample data voor demo  

## Hackathon Project

Dit project is ontwikkeld voor de hackathon 0710 met als doel een gebruiksvriendelijk platform te creëren voor het ontdekken en beoordelen van AI-persona's.