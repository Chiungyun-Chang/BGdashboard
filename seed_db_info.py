import json
from db_manager import get_db_connection

GAME_INFO = {
    "Catan": {
        "desc": "Build settlements, trade resources, and expand your empire on the island of Catan. Race to 10 victory points!",
        "tags": ["Dice Rolling", "Trading", "Building"],
    },
    "Pandemic": {
        "desc": "Work as a team to contain four deadly diseases spreading across the globe. Coordinate your actions to save the world!",
        "tags": ["Teamwork", "Strategy", "Urgent"],
    },
    "7 Wonders": {
        "desc": "Draft cards to develop your civilization across three ages. Balance military, science, and wonders to achieve the highest score!",
        "tags": ["Card Drafting", "Fast-Paced", "Multiple Paths"],
    },
    "Ticket to Ride": {
        "desc": "Collect train cards and claim railway routes across the map. Complete your destination tickets to earn points and block opponents!",
        "tags": ["Route Building", "Beginner-Friendly", "Beautiful Map"],
    },
    "Codenames": {
        "desc": "Two rival spymasters give one-word clues to help their teams identify secret agents. Avoid the assassin or lose instantly!",
        "tags": ["Word Game", "Team Play", "Quick"],
    },
    "Terraforming Mars": {
        "desc": "Compete to transform Mars into a habitable planet by raising temperature, oxygen, and ocean levels through card-driven projects.",
        "tags": ["Engine Building", "Long Game", "Sci-Fi"],
    },
    "Wingspan": {
        "desc": "Attract birds to your wildlife preserve. Each bird you play triggers powerful chain reactions in your growing engine.",
        "tags": ["Engine Building", "Card Collection", "Relaxing"],
    },
    "Scythe": {
        "desc": "Conquer territory, enlist workers, and build mechs in an alternate-history 1920s Europe. Area control meets engine building.",
        "tags": ["Area Control", "Engine Building", "Stunning Art"],
    },
    "Dominion": {
        "desc": "The original deck-builder! Craft a powerful deck from hundreds of kingdom cards to accumulate victory points.",
        "tags": ["Deck Building", "Fast", "High Replayability"],
    },
    "Splendor": {
        "desc": "Collect gem tokens and develop gem mines to attract nobles. A smooth engine-builder with beautiful poker-chip gems.",
        "tags": ["Engine Building", "Beginner-Friendly", "Quick"],
    },
    "Viticulture": {
        "desc": "Manage a Tuscan vineyard through the seasons \u2014 plant vines, harvest grapes, and produce wine to fill orders.",
        "tags": ["Worker Placement", "Relaxing", "Strategic"],
    },
    "Agricola": {
        "desc": "Build a farm from scratch: plow fields, build rooms, and gather livestock \u2014 but feed your family every harvest!",
        "tags": ["Worker Placement", "Resource Mgmt", "Challenging"],
    },
    "Brass: Birmingham": {
        "desc": "Build industries and rail networks in industrial-era Birmingham. One of the highest-rated strategy games ever made.",
        "tags": ["Network Building", "Economic", "Deep Strategy"],
    },
    "Root": {
        "desc": "Asymmetric woodland warfare \u2014 each faction has completely different rules and win conditions. Cute but cutthroat.",
        "tags": ["Asymmetric", "Area Control", "High Skill"],
    },
    "Arkham Horror": {
        "desc": "Cooperatively investigate strange occurrences in 1920s Arkham before an Ancient One awakens and destroys the world.",
        "tags": ["Cooperative", "Thematic", "Long Game"],
    },
    "Mansions of Madness": {
        "desc": "App-driven Lovecraftian horror. Explore haunted mansions, solve puzzles, and try not to go insane.",
        "tags": ["App-Driven", "Cooperative", "Story-Rich"],
    },
    "Pandemic Legacy: Season 1": {
        "desc": "A campaign version of Pandemic where your choices permanently change the game. Cities fall, characters evolve, and the board transforms.",
        "tags": ["Legacy", "Cooperative", "Campaign"],
    },
    "Betrayal at House on the Hill": {
        "desc": "Explore a haunted house tile by tile \u2014 until one player becomes the traitor and triggers one of 50 unique haunts.",
        "tags": ["Traitor Mechanic", "Exploration", "Spooky"],
    },
    "The Resistance: Avalon": {
        "desc": "Merlin knows the traitors but can't reveal himself. Hidden roles and social deduction in Arthurian legend.",
        "tags": ["Hidden Roles", "Social Deduction", "Bluffing"],
    },
    "Ultimate Werewolf": {
        "desc": "Classic social deduction party game. Villagers try to identify the werewolves before they're all eliminated.",
        "tags": ["Social Deduction", "Party", "Large Groups"],
    },
    "Dixit": {
        "desc": "Use dreamlike illustrated cards to tell stories that are not too obvious and not too obscure. A game of imagination.",
        "tags": ["Creative", "Family-Friendly", "Storytelling"],
    },
    "Blood Rage": {
        "desc": "Draft cards and lead your Viking clan to glory before Ragnarok ends the world. Combat, drafting, and area control.",
        "tags": ["Draft", "Area Control", "Viking Theme"],
    },
    "Twilight Imperium: Fourth Edition": {
        "desc": "The ultimate space opera. Build galactic empires, negotiate politics, and wage war across an 8+ hour epic session.",
        "tags": ["Epic Scale", "Negotiation", "4X"],
    },
    "7 Wonders Duel": {
        "desc": "A two-player adaptation of 7 Wonders with tighter, more interactive gameplay. Science victories add exciting tension.",
        "tags": ["2-Player", "Card Drafting", "Fast"],
    }
}

def update_db():
    conn = get_db_connection()
    if not conn:
        print("Failed to connect to DB.")
        return

    cursor = conn.cursor()
    
    # 1. Add columns to games table if they don't exist
    print("Checking database schema...")
    try:
        cursor.execute("ALTER TABLE games ADD COLUMN description TEXT;")
        print("Added 'description' column.")
    except Exception as e:
        print("Description column already exists or error:", e)
        
    try:
        cursor.execute("ALTER TABLE games ADD COLUMN tags VARCHAR(255);")
        print("Added 'tags' column.")
    except Exception as e:
        print("Tags column already exists or error:", e)

    try:
        cursor.execute("ALTER TABLE games ADD COLUMN icon VARCHAR(10);")
        print("Added 'icon' column.")
    except Exception as e:
        print("Icon column already exists or error:", e)

    # 2. Update the games
    print("Updating game information...")
    for game_name, info in GAME_INFO.items():
        desc = info.get("desc", "")
        tags_json = json.dumps(info.get("tags", []))
        icon = info.get("icon", "🎲")
        try:
            cursor.execute(
                "UPDATE games SET description = %s, tags = %s, icon = %s WHERE name = %s",
                (desc, tags_json, icon, game_name)
            )
        except Exception as e:
            # Fallback if the column name is game_name instead of name
            try:
                cursor.execute(
                    "UPDATE BoardGames SET description = %s, tags = %s, icon = %s WHERE game_name = %s",
                    (desc, tags_json, icon, game_name)
                )
            except Exception as inner_e:
                print(f"Failed to update {game_name}: {inner_e}")
                
    conn.commit()
    cursor.close()
    conn.close()
    print("Database update complete!")

if __name__ == "__main__":
    update_db()
