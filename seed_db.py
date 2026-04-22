"""
seed_db.py
----------
Populates the database with realistic test data for 8 player personas.
Each player has a distinct play style so the ML recommender has meaningful
patterns to learn from.

Run with: python seed_db.py
"""

import random
from dotenv import load_dotenv
from db_manager import get_db_connection
from mysql.connector import Error

load_dotenv()

# ── Player Personas with preferred games ──────────────────────────────────────
# Each persona has 4-5 "favourite" games they'll win often, plus others they try.
PLAYERS = {
    "Alice": {
        "favorites": ["Catan", "Viticulture", "Brass: Birmingham", "Root"],
        "tries": ["Terraforming Mars", "Scythe", "Agricola"],
        "score_range": (60, 120),
    },
    "Bob": {
        "favorites": ["Pandemic", "Arkham Horror", "Betrayal at House on the Hill", "Pandemic Legacy: Season 1"],
        "tries": ["Mansions of Madness", "Codenames", "The Resistance: Avalon"],
        "score_range": (0, 0),  # coop, no scores
    },
    "Charlie": {
        "favorites": ["Dominion", "7 Wonders", "Blood Rage", "7 Wonders Duel"],
        "tries": ["Wingspan", "Splendor", "Scythe"],
        "score_range": (30, 80),
    },
    "Diana": {
        "favorites": ["The Resistance: Avalon", "Ultimate Werewolf", "Codenames", "Dixit"],
        "tries": ["Betrayal at House on the Hill", "Pandemic", "Catan"],
        "score_range": (0, 0),  # party games have no scores
    },
    "Eve": {
        "favorites": ["Terraforming Mars", "Agricola", "Brass: Birmingham", "Scythe"],
        "tries": ["7 Wonders", "Root", "Viticulture"],
        "score_range": (40, 100),
    },
    "Frank": {
        "favorites": ["Twilight Imperium: Fourth Edition", "Root", "Scythe", "Blood Rage"],
        "tries": ["Brass: Birmingham", "Agricola", "Terraforming Mars"],
        "score_range": (50, 150),
    },
    "Grace": {
        "favorites": ["Wingspan", "Splendor", "Dixit", "Viticulture"],
        "tries": ["7 Wonders Duel", "Pandemic", "Catan"],
        "score_range": (20, 80),
    },
    "Henry": {
        "favorites": ["Arkham Horror", "Mansions of Madness", "Pandemic Legacy: Season 1", "Betrayal at House on the Hill"],
        "tries": ["The Resistance: Avalon", "Codenames", "Ultimate Werewolf"],
        "score_range": (0, 0),  # thematic, no scores
    },
}

# Games that truly have no scores (coop/party)
NO_SCORE_GAMES = {
    "Pandemic", "Arkham Horror", "Mansions of Madness",
    "Pandemic Legacy: Season 1", "The Resistance: Avalon",
    "Ultimate Werewolf", "Dixit", "Codenames",
    "Betrayal at House on the Hill",
}

def get_game_ids(cursor):
    """Fetch all game_id -> name mappings from DB."""
    cursor.execute("SELECT game_id, name FROM games")
    return {name: gid for gid, name in cursor.fetchall()}

def ensure_player(cursor, conn, player_name):
    """Insert player if not exists, return player_id."""
    cursor.execute("SELECT player_id FROM players WHERE player_name = %s", (player_name,))
    row = cursor.fetchone()
    if row:
        return row[0]
    cursor.execute("INSERT INTO players (player_name) VALUES (%s)", (player_name,))
    conn.commit()
    return cursor.lastrowid

def seed():
    conn = get_db_connection()
    if not conn:
        print("❌ Could not connect to database. Check your .env file.")
        return

    cursor = conn.cursor()
    game_map = get_game_ids(cursor)

    if not game_map:
        print("❌ No games found in the 'games' table. Please populate games first.")
        conn.close()
        return

    print(f"✅ Found {len(game_map)} games in database.")
    total_inserted = 0

    for player_name, persona in PLAYERS.items():
        player_id = ensure_player(cursor, conn, player_name)
        print(f"\n👤 Seeding player: {player_name} (id={player_id})")

        # Build their game list: 8 plays on favorites, 2 plays on tries
        game_plan = (
            [(g, True)  for g in persona["favorites"]] * 2 +   # 2x favorites → likely win
            [(g, False) for g in persona["favorites"]] +        # 1x favorites → sometimes lose
            [(g, False) for g in persona["tries"]]              # 1x try → explore
        )
        random.shuffle(game_plan)

        for game_name, likely_win in game_plan:
            if game_name not in game_map:
                print(f"  ⚠️ Skipping '{game_name}' - not found in games table.")
                continue

            game_id = game_map[game_name]
            is_winner = 1 if (likely_win and random.random() < 0.72) else 0

            # Score logic
            if game_name in NO_SCORE_GAMES:
                score = None
            else:
                lo, hi = persona["score_range"]
                score = random.randint(lo, hi) if lo < hi else None

            try:
                cursor.execute(
                    "INSERT INTO player_history (player_id, game_id, score, is_winner) VALUES (%s, %s, %s, %s)",
                    (player_id, game_id, score, is_winner)
                )
                total_inserted += 1
                result_str = "🏆 WIN" if is_winner else "  loss"
                score_str = f"score={score}" if score is not None else "no score"
                print(f"  {result_str}  {game_name:<40} {score_str}")
            except Error as e:
                print(f"  ❌ Error inserting {game_name}: {e}")

        conn.commit()

    print(f"\n✅ Done! Inserted {total_inserted} match records across {len(PLAYERS)} players.")
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed()
    