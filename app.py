import os
import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS
import secrets
from datetime import datetime

app = Flask(__name__)
CORS(app)

# --- DATABASE CONFIG ---
DB_NAME = "database.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# --- INITIALIZE DATABASE (Creates Tables automatically) ---
def init_db():
    with app.app_context():
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # 1. Create Tables
        cursor.executescript('''
            CREATE TABLE IF NOT EXISTS Employees (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                Username TEXT,
                EmployeeID TEXT UNIQUE,
                MobileNumber TEXT,
                Designation TEXT,
                ApiToken TEXT,
                SecurePIN TEXT
            );
            
            CREATE TABLE IF NOT EXISTS Activitylogs (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                EmployeeID TEXT,
                Area TEXT,
                Pad TEXT,
                Well TEXT,
                Description TEXT,
                ActivityType TEXT,
                Date DATETIME
            );

            CREATE TABLE IF NOT EXISTS LoginLogs (
                LogID INTEGER PRIMARY KEY AUTOINCREMENT,
                EmployeeID TEXT,
                LoginTime DATETIME
            );

            CREATE TABLE IF NOT EXISTS Reports (
                ReportID INTEGER PRIMARY KEY AUTOINCREMENT,
                EmployeeID TEXT,
                Title TEXT,
                Content TEXT,
                ReportDate DATETIME
            );
            
            -- Master Tables
            CREATE TABLE IF NOT EXISTS AreaMaster (AreaID INTEGER PRIMARY KEY, AreaName TEXT);
            CREATE TABLE IF NOT EXISTS WellPadMaster (WellPadId INTEGER PRIMARY KEY, WellPadName TEXT, AreaID INTEGER);
            CREATE TABLE IF NOT EXISTS WellMaster (WellId INTEGER PRIMARY KEY, WellName TEXT, WellPadId INTEGER);
        ''')
        conn.commit()
        conn.close()
        print("✅ Database tables created successfully!")

# Initialize DB on startup
if __name__ == '__main__':
    init_db()
    # Runs on Port 5000 by default
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)