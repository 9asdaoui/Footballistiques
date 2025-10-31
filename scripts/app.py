from sqlalchemy import select
from db_connection import get_engine, init_db, competition, saison, equipe, joueur, statistiquejoueur, resultatmatch
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import (
    Table, Column, Integer, String, Numeric, Text, text, ForeignKey, DateTime, select, desc, MetaData, func, insert, delete
)

engine = get_engine()

def get_top_ten_buts():
    
    stmt = select(
        joueur.c.nomjoueur,
        statistiquejoueur.c.buts
    ).select_from(
        joueur
        .join(statistiquejoueur, joueur.c.idjoueur == statistiquejoueur.c.idjoueur )
    ).order_by(desc(
        statistiquejoueur.c.buts)
    ).limit(10)

    try: 
        with engine.connect() as connection:
            data = connection.execute(stmt)
            return data
    except SQLAlchemyError as e:
        return "error: " , e
    
# data = get_top_ten_buts()

# for row in data:
#     print(row)


