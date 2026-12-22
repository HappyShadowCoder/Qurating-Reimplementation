"""Demo user lookup module (safe to delete/close PR)."""


def find_user_by_email(db, email):
    # Triggers critical Security Agent SQLi finding + HITL pause
    query = f"SELECT id, email, role FROM users WHERE email = '{email}'"
    return db.execute(query).fetchone()


def list_active_users(db):
    return db.execute("SELECT id, email FROM users WHERE active = 1").fetchall()
