# Board Game Dashboard & Recommender

A web dashboard that tracks a board game group's play history and recommends games each player hasn't tried yet, based on what they already play and win.

**Live demo:** https://bgdashboard.onrender.com
> Hosted on Render's free plan. The first load after a quiet period can take about 30 seconds while the server wakes up.

*Team project (3 members) for a Mission College course, Spring 2026.*

![Community dashboard](docs/screenshots/dashboard.png)

## Features

- **Community dashboard:** shows the most-played game, its top champions, and a live feed of recent results.
- **Player profiles:** each player gets their personal-best games and a radar chart of play style (strategy, luck, negotiation, deduction, cooperation, organization).
- **Game recommendations:** a k-nearest-neighbors model (cosine similarity) compares each unplayed game to the player's preference profile and ranks them with a match score.
- **Game catalog:** browsable cards for 23 games with player count, play time, complexity and tags.
- **Admin tools:** password-protected forms to log, edit or delete match results and manage players.

| Player profile & recommendations | Game catalog |
|---|---|
| ![Recommendations](docs/screenshots/recommendations.png) | ![Explore games](docs/screenshots/explore-games.png) |

## How the recommendations work

1. **Game features:** each game is described by 8 numeric features between 0 and 1: strategy, luck, negotiation, deduction, deck building, cooperation, complexity and duration. These are derived from BoardGameGeek-style data (see `bgg.py`).
2. **Player profile:** a weighted average of the features of games the player has played, weighted by how well they performed (wins and relative scores).
3. **Matching:** k-nearest neighbors with cosine distance finds the unplayed games closest to that profile. Similarity is shown as the match percentage.

## Tech stack

Python · Streamlit · pandas · NumPy · scikit-learn · Plotly · MySQL-compatible cloud database · Render

## Run locally

Requirements: Python 3.11+ and a MySQL-compatible database (local MySQL, TiDB Cloud, Railway, etc.).

```bash
git clone https://github.com/chiungyun-chang/BGdashboard.git
cd BGdashboard
pip install -r requirements.txt

# Create the tables
mysql -u <user> -p < database_setup.sql

# Add your database credentials
cp .env.example .env
#   then edit .env: DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
#   add ADMIN_PASSWORD=<choose one> to unlock the admin forms

streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

```
app.py               Streamlit UI: dashboard, catalog, profiles, admin forms
recommender.py       KNN recommendation engine
db_manager.py        Database connection and read/write functions
bgg.py               Converts BoardGameGeek-style data into the 8 ML features
data/                Game feature vectors and catalog data
database_setup.sql   Table definitions
render.yaml          Render deployment blueprint
```

## Team

| Member | Area |
|---|---|
| CY (Chiung-Yun Chang) | ML recommendation engine (`recommender.py`, `data/`) |
| R | Database and backend (MySQL schema, CRUD) |
| Yza | Front-end UI and Plotly charts |
