-- database_setup.sql
-- Run this script in your MySQL interface (e.g. phpMyAdmin, MySQL Workbench, TiDB Cloud)
-- to create the necessary tables for the boardgame recommendation system.

CREATE DATABASE IF NOT EXISTS bg_dashboard_v2 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE bg_dashboard_v2;

-- 1. Members Table: Stores user accounts
CREATE TABLE IF NOT EXISTS members (
    player_id   INT AUTO_INCREMENT PRIMARY KEY,
    player_name VARCHAR(50) NOT NULL UNIQUE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Game Catalog Table: Stores all games and their 8 computed ML vector scores
CREATE TABLE IF NOT EXISTS game_catalog (
    game_id       INT AUTO_INCREMENT PRIMARY KEY,
    title         VARCHAR(100) NOT NULL UNIQUE,
    strategy      FLOAT NOT NULL DEFAULT 0.0,
    luck          FLOAT NOT NULL DEFAULT 0.0,
    negotiation   FLOAT NOT NULL DEFAULT 0.0,
    deduction     FLOAT NOT NULL DEFAULT 0.0,
    deck_building FLOAT NOT NULL DEFAULT 0.0,
    cooperation   FLOAT NOT NULL DEFAULT 0.0,
    complexity    FLOAT NOT NULL DEFAULT 0.0,
    duration_norm FLOAT NOT NULL DEFAULT 0.0,
    category      VARCHAR(50) DEFAULT 'Strategy',
    description   TEXT,
    icon          VARCHAR(10) DEFAULT '🎲',
    tags          JSON,
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- 3. Match Records Table: Records every match played.
CREATE TABLE IF NOT EXISTS match_records (
    history_id  INT AUTO_INCREMENT PRIMARY KEY,
    player_id   INT NOT NULL,
    game_id     INT NOT NULL,
    score       INT DEFAULT NULL,
    is_winner   TINYINT(1) DEFAULT 0,   -- 1 = True, 0 = False
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (player_id) REFERENCES members(player_id)     ON DELETE CASCADE,
    FOREIGN KEY (game_id)   REFERENCES game_catalog(game_id)  ON DELETE CASCADE
);

-- ==========================================
-- Quick test (optional)
-- ==========================================
-- INSERT INTO members (player_name) VALUES ('Alice');
-- INSERT INTO match_records (player_id, game_id, score, is_winner) VALUES (1, 1, 10, 1);
