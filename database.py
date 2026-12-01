import sqlite3
import pymysql
import pymysql.cursors
from flask import g, current_app
import re
import os

_db_engine = None  # 'mysql' or 'sqlite'

def detect_db_engine():
    """Detect whether MySQL is accessible, else fallback to SQLite."""
    global _db_engine
    if _db_engine is not None:
        return _db_engine

    mode = current_app.config.get('DB_MODE', 'auto')
    if mode == 'sqlite':
        _db_engine = 'sqlite'
        return _db_engine

    if mode in ('auto', 'mysql'):
        try:
            conn = pymysql.connect(
                host=current_app.config['MYSQL_HOST'],
                port=current_app.config['MYSQL_PORT'],
                user=current_app.config['MYSQL_USER'],
                password=current_app.config['MYSQL_PASSWORD'],
                connect_timeout=2
            )
            # Ensure database exists
            with conn.cursor() as cur:
                cur.execute(f"CREATE DATABASE IF NOT EXISTS `{current_app.config['MYSQL_DB']}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
            conn.select_db(current_app.config['MYSQL_DB'])
            conn.close()
            _db_engine = 'mysql'
            print("[DB] Connected to MySQL database successfully.")
            return _db_engine
        except Exception as e:
            if mode == 'mysql':
                print(f"[DB ERROR] MySQL forced but connection failed: {e}")
                raise e
            print(f"[DB NOTICE] MySQL connection failed ({e}). Auto-falling back to local SQLite database.")
            _db_engine = 'sqlite'
            return _db_engine

    _db_engine = 'sqlite'
    return _db_engine


def get_db():
    """Get or create database connection for the current Flask request context."""
    engine = detect_db_engine()
    if 'db' not in g:
        if engine == 'mysql':
            g.db = pymysql.connect(
                host=current_app.config['MYSQL_HOST'],
                port=current_app.config['MYSQL_PORT'],
                user=current_app.config['MYSQL_USER'],
                password=current_app.config['MYSQL_PASSWORD'],
                database=current_app.config['MYSQL_DB'],
                cursorclass=pymysql.cursors.DictCursor,
                autocommit=False,
                charset='utf8mb4'
            )
            g.engine = 'mysql'
        else:
            conn = sqlite3.connect(current_app.config['SQLITE_PATH'])
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA foreign_keys = ON;")
            g.db = conn
            g.engine = 'sqlite'
    return g.db


def close_db(e=None):
    """Close the database connection on request teardown."""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def query_db(query, args=(), one=False, commit=False):
    """
    Execute SQL query regardless of whether MySQL or SQLite is running.
    Query should use standard `%s` placeholders. If running on SQLite,
    `%s` will be translated to `?`.
    Returns dicts for SELECT, or lastrowid/affected rows for INSERT/UPDATE.
    """
    db = get_db()
    engine = getattr(g, 'engine', _db_engine or 'sqlite')

    if engine == 'sqlite':
        # Convert %s to ? for SQLite
        sqlite_query = query.replace('%s', '?')
        cur = db.cursor()
        try:
            cur.execute(sqlite_query, args)
            if commit:
                db.commit()
                last_id = cur.lastrowid
                rowcount = cur.rowcount
                cur.close()
                return last_id if last_id else rowcount

            rows = cur.fetchall()
            cur.close()
            # Convert sqlite3.Row to regular dicts
            result = [dict(row) for row in rows]
            return (result[0] if result else None) if one else result
        except Exception as err:
            if commit:
                db.rollback()
            raise err
    else:
        # MySQL via PyMySQL
        try:
            with db.cursor() as cur:
                cur.execute(query, args)
                if commit:
                    db.commit()
                    return cur.lastrowid if cur.lastrowid else cur.rowcount
                rows = cur.fetchall()
                return (rows[0] if rows else None) if one else rows
        except Exception as err:
            if commit:
                db.rollback()
            raise err


def init_db():
    """Create tables and seed initial data if database is empty."""
    engine = detect_db_engine()
    db = get_db()
    
    if engine == 'mysql':
        _create_mysql_tables(db)
    else:
        _create_sqlite_tables(db)
    
    # Check if admin user exists; if not, seed data
    admin = query_db("SELECT id FROM users WHERE email = %s", ('admin@jaihind.in',), one=True)
    if not admin:
        from seed_data import seed_all
        seed_all()
        print("[DB] Initial seed data loaded successfully.")


def _create_mysql_tables(conn):
    tables = [
        """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(120) NOT NULL,
            email VARCHAR(150) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            phone VARCHAR(20),
            role VARCHAR(20) DEFAULT 'aspirant',
            target_entry VARCHAR(50) DEFAULT 'CDS',
            education VARCHAR(100) DEFAULT 'B.Tech / Engineering',
            physical_score INT DEFAULT 0,
            written_prep_percent INT DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS recruitment_notices (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            force_branch VARCHAR(50) NOT NULL,
            entry_name VARCHAR(100) NOT NULL,
            age_min FLOAT NOT NULL,
            age_max FLOAT NOT NULL,
            qualification VARCHAR(255) NOT NULL,
            application_start DATE,
            application_end DATE,
            official_link VARCHAR(255) NOT NULL,
            status VARCHAR(30) DEFAULT 'Active',
            description TEXT,
            notification_type VARCHAR(50) DEFAULT 'Officer Entry',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS heroes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(150) NOT NULL,
            rank_title VARCHAR(100) NOT NULL,
            award VARCHAR(100) NOT NULL,
            battle VARCHAR(150) NOT NULL,
            service_branch VARCHAR(50) NOT NULL,
            regiment VARCHAR(150),
            year INT NOT NULL,
            summary TEXT NOT NULL,
            citation TEXT NOT NULL,
            image_url VARCHAR(255),
            quote VARCHAR(255),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_categories (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(150) NOT NULL,
            slug VARCHAR(100) NOT NULL UNIQUE,
            description TEXT,
            duration_minutes INT DEFAULT 15,
            total_questions INT DEFAULT 10,
            force_tag VARCHAR(50) DEFAULT 'All Armed Forces',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_questions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_id INT NOT NULL,
            question_text TEXT NOT NULL,
            option_a VARCHAR(255) NOT NULL,
            option_b VARCHAR(255) NOT NULL,
            option_c VARCHAR(255) NOT NULL,
            option_d VARCHAR(255) NOT NULL,
            correct_option CHAR(1) NOT NULL,
            explanation TEXT,
            FOREIGN KEY (category_id) REFERENCES quiz_categories(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            category_id INT NOT NULL,
            score INT NOT NULL,
            total_marks INT NOT NULL,
            percentage FLOAT NOT NULL,
            time_taken_seconds INT NOT NULL,
            status VARCHAR(20) DEFAULT 'Completed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES quiz_categories(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_responses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            attempt_id INT NOT NULL,
            question_id INT NOT NULL,
            selected_option CHAR(1),
            is_correct BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (attempt_id) REFERENCES quiz_attempts(id) ON DELETE CASCADE,
            FOREIGN KEY (question_id) REFERENCES quiz_questions(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """,
        """
        CREATE TABLE IF NOT EXISTS readiness_tracker (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL UNIQUE,
            physical_1600m VARCHAR(20) DEFAULT 'Pending',
            physical_pushups INT DEFAULT 0,
            physical_chinups INT DEFAULT 0,
            written_gk_status VARCHAR(20) DEFAULT 'In Progress',
            written_math_status VARCHAR(20) DEFAULT 'In Progress',
            written_eng_status VARCHAR(20) DEFAULT 'In Progress',
            ssb_stage1_status VARCHAR(20) DEFAULT 'Not Started',
            notes TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """
    ]
    with conn.cursor() as cur:
        for sql in tables:
            cur.execute(sql)
    conn.commit()


def _create_sqlite_tables(conn):
    tables = [
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            phone TEXT,
            role TEXT DEFAULT 'aspirant',
            target_entry TEXT DEFAULT 'CDS',
            education TEXT DEFAULT 'B.Tech / Engineering',
            physical_score INTEGER DEFAULT 0,
            written_prep_percent INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS recruitment_notices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            force_branch TEXT NOT NULL,
            entry_name TEXT NOT NULL,
            age_min REAL NOT NULL,
            age_max REAL NOT NULL,
            qualification TEXT NOT NULL,
            application_start DATE,
            application_end DATE,
            official_link TEXT NOT NULL,
            status TEXT DEFAULT 'Active',
            description TEXT,
            notification_type TEXT DEFAULT 'Officer Entry',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS heroes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            rank_title TEXT NOT NULL,
            award TEXT NOT NULL,
            battle TEXT NOT NULL,
            service_branch TEXT NOT NULL,
            regiment TEXT,
            year INTEGER NOT NULL,
            summary TEXT NOT NULL,
            citation TEXT NOT NULL,
            image_url TEXT,
            quote TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            slug TEXT NOT NULL UNIQUE,
            description TEXT,
            duration_minutes INTEGER DEFAULT 15,
            total_questions INTEGER DEFAULT 10,
            force_tag TEXT DEFAULT 'All Armed Forces',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            question_text TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            correct_option TEXT NOT NULL,
            explanation TEXT,
            FOREIGN KEY (category_id) REFERENCES quiz_categories(id) ON DELETE CASCADE
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            total_marks INTEGER NOT NULL,
            percentage REAL NOT NULL,
            time_taken_seconds INTEGER NOT NULL,
            status TEXT DEFAULT 'Completed',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (category_id) REFERENCES quiz_categories(id) ON DELETE CASCADE
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS quiz_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attempt_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            selected_option TEXT,
            is_correct INTEGER DEFAULT 0,
            FOREIGN KEY (attempt_id) REFERENCES quiz_attempts(id) ON DELETE CASCADE,
            FOREIGN KEY (question_id) REFERENCES quiz_questions(id) ON DELETE CASCADE
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS readiness_tracker (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            physical_1600m TEXT DEFAULT 'Pending',
            physical_pushups INTEGER DEFAULT 0,
            physical_chinups INTEGER DEFAULT 0,
            written_gk_status TEXT DEFAULT 'In Progress',
            written_math_status TEXT DEFAULT 'In Progress',
            written_eng_status TEXT DEFAULT 'In Progress',
            ssb_stage1_status TEXT DEFAULT 'Not Started',
            notes TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        """
    ]
    cur = conn.cursor()
    for sql in tables:
        cur.execute(sql)
    conn.commit()
    cur.close()
