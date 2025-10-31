from sqlalchemy import text
from db_connection import get_engine


def clear_all_tables():
    engine = get_engine()
    
    with engine.connect() as conn:
        # Delete in reverse order due to foreign key constraints
        print("Clearing tables...")
        conn.execute(text("DELETE FROM statistiquejoueur"))
        conn.execute(text("DELETE FROM resultatmatch"))
        conn.execute(text("DELETE FROM joueur"))
        conn.execute(text("DELETE FROM equipe"))
        conn.execute(text("DELETE FROM saison"))
        conn.execute(text("DELETE FROM competition"))
        conn.commit()
        print("All tables cleared!")

if __name__ == "__main__":
    clear_all_tables()