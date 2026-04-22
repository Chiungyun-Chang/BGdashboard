"""
game_info.py
------------
Display content for the Explore Games carousel.
This file is separate from the ML data (games.json) so you can freely
edit descriptions and tags without touching any ML logic.

HOW TO ADD / EDIT A GAME:
--------------------------
1. Find the game name (must match exactly what is in games.json).
2. Add or update an entry in GAME_INFO with the format below:

    "Game Name": {
        "desc": "One or two sentences introducing the game.",
        "tags": ["Tag1", "Tag2", "Tag3"],   # 2-4 short tags
    },

3. Save the file. The carousel will automatically pick it up on the next app reload.

NOTES:
- If a game has no entry here, the carousel card will simply show no description/tags.
- Tags appear as small pills at the bottom of each card.
"""

GAME_INFO = {
    "Catan": {
        "icon": "🎲",
        "desc": "<strong>The Classic Settler's Game</strong></p><p>Build settlements, trade resources, and expand your empire on the island of Catan. Roll dice, negotiate with other players, and race to 10 victory points!",
        "tags": ["🎲 Dice Rolling", "🤝 Trading", "🏘️ Building"],
    },
    "Pandemic": {
        "icon": "🦠",
        "desc": "<strong>Save Humanity Together</strong></p><p>Work as a team to contain four deadly diseases spreading across the globe. Each player has unique abilities - coordinate your actions to save the world!",
        "tags": ["🤝 Teamwork", "🧠 Strategy", "⏰ Urgent"],
    },
    "7 Wonders": {
        "icon": "🏛️",
        "desc": "<strong>Build an Ancient Civilization</strong></p><p>Draft cards to develop your civilization across three ages. Balance military, science, commerce, and wonders to achieve the highest score!",
        "tags": ["🃏 Card Drafting", "⚡ Fast-Paced", "🛤️ Multiple Paths"],
    },
    "Ticket to Ride": {
        "icon": "🚂",
        "desc": "<strong>Cross-Country Train Adventure</strong></p><p>Collect train cards and claim railway routes across the map. Complete your destination tickets to earn points and block opponents!",
        "tags": ["🛤️ Route Building", "👶 Beginner-Friendly", "🗺️ Beautiful Map"],
    },
    "Codenames": {
        "icon": "🕵️",
        "desc": "<strong>Word Association Spy Game</strong></p><p>Two rival spymasters give one-word clues to help their teams identify secret agents. Avoid the assassin or lose instantly!",
        "tags": ["🔠 Word Game", "👥 Team Play", "⚡ Quick"],
    },
    # ── Add more games below ──────────────────────────────────────────────────
    "Terraforming Mars": {
        "icon": "🚀",
        "desc": "Compete to transform Mars into a habitable planet by raising temperature, oxygen, and ocean levels through card-driven projects.",
        "tags": ["Engine Building", "Long Game", "Sci-Fi"],
    },
    "Wingspan": {
        "icon": "🐦",
        "desc": "Attract birds to your wildlife preserve. Each bird you play triggers powerful chain reactions in your growing engine.",
        "tags": ["Engine Building", "Card Collection", "Relaxing"],
    },
    "Scythe": {
        "icon": "⚔️",
        "desc": "Conquer territory, enlist workers, and build mechs in an alternate-history 1920s Europe. Area control meets engine building.",
        "tags": ["Area Control", "Engine Building", "Stunning Art"],
    },
    "Dominion": {
        "icon": "🏰",
        "desc": "The original deck-builder! Craft a powerful deck from hundreds of kingdom cards to accumulate victory points.",
        "tags": ["Deck Building", "Fast", "High Replayability"],
    },
    "Splendor": {
        "icon": "💎",
        "desc": "Collect gem tokens and develop gem mines to attract nobles. A smooth engine-builder with beautiful poker-chip gems.",
        "tags": ["Engine Building", "Beginner-Friendly", "Quick"],
    },
    "Viticulture": {
        "icon": "🍇",
        "desc": "Manage a Tuscan vineyard through the seasons — plant vines, harvest grapes, and produce wine to fill orders.",
        "tags": ["Worker Placement", "Relaxing", "Strategic"],
    },
    "Agricola": {
        "icon": "🌾",
        "desc": "Build a farm from scratch: plow fields, build rooms, and gather livestock — but feed your family every harvest!",
        "tags": ["Worker Placement", "Resource Mgmt", "Challenging"],
    },
    "Brass: Birmingham": {
        "icon": "🏭",
        "desc": "Build industries and rail networks in industrial-era Birmingham. One of the highest-rated strategy games ever made.",
        "tags": ["Network Building", "Economic", "Deep Strategy"],
    },
    "Root": {
        "icon": "🦊",
        "desc": "Asymmetric woodland warfare — each faction has completely different rules and win conditions. Cute but cutthroat.",
        "tags": ["Asymmetric", "Area Control", "High Skill"],
    },
    "Arkham Horror": {
        "icon": "🐙",
        "desc": "Cooperatively investigate strange occurrences in 1920s Arkham before an Ancient One awakens and destroys the world.",
        "tags": ["Cooperative", "Thematic", "Long Game"],
    },
    "Mansions of Madness": {
        "icon": "🐙",
        "desc": "App-driven Lovecraftian horror. Explore haunted mansions, solve puzzles, and try not to go insane.",
        "tags": ["App-Driven", "Cooperative", "Story-Rich"],
    },
    "Pandemic Legacy: Season 1": {
        "icon": "💉",
        "desc": "A campaign version of Pandemic where your choices permanently change the game. Cities fall, characters evolve, and the board transforms.",
        "tags": ["Legacy", "Cooperative", "Campaign"],
    },
    "Betrayal at House on the Hill": {
        "icon": "👻",
        "desc": "Explore a haunted house tile by tile — until one player becomes the traitor and triggers one of 50 unique haunts.",
        "tags": ["Traitor Mechanic", "Exploration", "Spooky"],
    },
    "The Resistance: Avalon": {
        "icon": "🗡️",
        "desc": "Merlin knows the traitors but can't reveal himself. Hidden roles and social deduction in Arthurian legend.",
        "tags": ["Hidden Roles", "Social Deduction", "Bluffing"],
    },
    "Ultimate Werewolf": {
        "icon": "🐺",
        "desc": "Classic social deduction party game. Villagers try to identify the werewolves before they're all eliminated.",
        "tags": ["Social Deduction", "Party", "Large Groups"],
    },
    "Dixit": {
        "icon": "🖼️",
        "desc": "Use dreamlike illustrated cards to tell stories that are not too obvious and not too obscure. A game of imagination.",
        "tags": ["Creative", "Family-Friendly", "Storytelling"],
    },
    "Blood Rage": {
        "icon": "🪓",
        "desc": "Draft cards and lead your Viking clan to glory before Ragnarok ends the world. Combat, drafting, and area control.",
        "tags": ["Draft", "Area Control", "Viking Theme"],
    },
    "Twilight Imperium: Fourth Edition": {
        "icon": "🌌",
        "desc": "The ultimate space opera. Build galactic empires, negotiate politics, and wage war across an 8+ hour epic session.",
        "tags": ["Epic Scale", "Negotiation", "4X"],
    },
    "7 Wonders Duel": {
        "icon": "⚔️",
        "desc": "A two-player adaptation of 7 Wonders with tighter, more interactive gameplay. Science victories add exciting tension.",
        "tags": ["2-Player", "Card Drafting", "Fast"],
    },
}
