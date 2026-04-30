# Game Attribute Calculation Methodology

This document outlines the mathematical formulas and keyword-matching logic used to convert raw board game data (typically sourced from BoardGameGeek) into our standard **8-dimensional Machine Learning profile**. All final vector values are normalized to a `[0.0, 1.0]` scale.

## 1. Mathematical Normalization

For continuous integers or floats from BGG, we use min-max scaling to bound them between 0 and 1.

### **Complexity**
BGG uses a "Weight" system rated from 1.0 to 5.0.
* **Formula**: `(Weight - 1.0) / 4.0`
* *Example*: A weight of 3.44 becomes `(3.44 - 1.0) / 4.0 = 0.61`

### **Duration (duration_norm)**
We use the average of the minimum and maximum playtime, capped at 180 minutes.
* **Formula**: `MIN( ((min_time + max_time) / 2) / 180.0 , 1.0 )`
* *Example*: A game playing 90-115 mins averages to 102.5 mins. `102.5 / 180 = 0.57`

---

## 2. Tag-Based Heuristics (Mechanics)

For gameplay mechanics (Strategy, Luck, Negotiation, Deduction, Deck Building, Cooperation), each game starts with a **Base Score** (usually `0.1` or `0.0`). We then scan the game's tags/mechanics and add specific weights. 

*All final scores are capped at `1.0`.*

### **Strategy** (Base = 0.1)
* `+0.5` if "worker placement"
* `+0.4` if "action points" OR "network and route building"
* `+0.4` if "engine building"
* `+0.2` if the game's Complexity score is > `0.6`

### **Luck / Randomness** (Base = 0.1)
* `+0.5` if "dice rolling" OR "push your luck"
* `+0.2` if "card drafting"

### **Negotiation & Social** (Base = 0.1)
* `+0.5` if "negotiation" OR "trading"
* `+0.4` if "bluffing"
* `+0.3` if "social deduction"

### **Deduction** (Base = 0.1)
* `+0.7` if "deduction"
* `+0.5` if "hidden roles" OR "secret unit deployment"
* `+0.4` if "memory"

### **Deck Building** (Base = 0.0)
* `Set to 1.0` if "deck, bag, and pool building"
* `+0.5` if "deck construction"

### **Cooperation** (Base = 0.0)
* `Set to 1.0` if "cooperative"
* `Set to 0.5` if "team-based" OR "partnerships"

---

## 3. Manual Overrides

Some games have been manually adjusted or added directly to the database, bypassing the BGG pipeline above. These are flagged here for traceability.

| Game | Field | Original | Override | Reason |
|------|-------|----------|----------|--------|
| Betrayal at House on the Hill | `luck` | 0.6 | **0.8** | Game is more luck-driven than BGG tags suggest; needed to trigger Fortune's Favorite type |
| Betrayal at House on the Hill | `cooperation` | 0.7 | **0.3** | Pre-haunt phase is mostly individual exploration, not true cooperation |
| Gloomhaven *(new)* | all | — | **manual** | Added directly; `complexity=1.0` as it is the heaviest game in the hobby. `strategy=0.5`, `cooperation=0.4`, `deduction=0.4`, `luck=0.1` |

> **Note**: All other games in the database were generated using the BGG pipeline formulas described in Section 2.

---

## 4. Example Pipeline Output

```json
[INPUT] Raw BGG Data:
{
    "name": "Scythe",
    "weight": 3.44,
    "min_time": 90.0,
    "max_time": 115.0,
    "tags": ["Action Points", "Engine Building", "Strategy"]
}

[OUTPUT] ML Vector:
{
    "strategy": 1.0,       // 0.1(base) + 0.4(action) + 0.4(engine) + 0.2(complexity>0.6) = 1.1 -> Capped at 1.0
    "luck": 0.1,           // base
    "negotiation": 0.1,    // base
    "deduction": 0.1,      // base
    "deck_building": 0.0,  // base
    "cooperation": 0.0,    // base
    "complexity": 0.61,    // (3.44-1)/4
    "duration_norm": 0.57  // 102.5 / 180
}
```
