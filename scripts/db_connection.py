from sqlalchemy import create_engine, MetaData, Table, Column, ForeignKey, Integer, String, Enum
from dotenv import load_dotenv
import os

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

def get_engine():
    url = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(url)
    return engine

metadata = MetaData()

competition = Table(
    "competition", metadata,
    Column("idcompetition", Integer, primary_key=True, autoincrement=True),
    Column("nomcompetition", String, nullable=False)
)

saison = Table(
    "saison", metadata,
    Column("id_saison", Integer, primary_key=True, autoincrement=True),
    Column("annee", String, nullable=False)
)

equipe = Table(
    "equipe", metadata,
    Column("idequipe", Integer, primary_key=True, autoincrement=True),
    Column("nomequipe", String, nullable=False),
    Column("idcompetition", Integer, ForeignKey("competition.idcompetition")),
    Column("idsaison", Integer, ForeignKey("saison.id_saison"))
)

joueur = Table(
    "joueur", metadata,
    Column("idjoueur", Integer, primary_key=True, autoincrement=True),
    Column("nomjoueur", String, nullable=False),
    Column("position", String, nullable=False),
    Column("nationalite", String),
    Column("id_equipe", Integer, ForeignKey("equipe.idequipe"))
)

resultatmatch = Table(
    "resultatmatch", metadata,
    Column("idresultat", Integer, primary_key=True, autoincrement=True),
    Column("idmatch", Integer, nullable=False),
    Column("idequipe", Integer, ForeignKey("equipe.idequipe")),
    Column("butsmarques", Integer, nullable=False),
    Column("butsconcedes", Integer, nullable=False),
    Column("resultat", Enum("Victoire", "Défaite", "Nul", name="match_result_enum"), nullable=False)
)

statistiquejoueur = Table(
    "statistiquejoueur", metadata,
    Column("idstats", Integer, primary_key=True, autoincrement=True),
    Column("idjoueur", Integer, ForeignKey("joueur.idjoueur")),
    Column("buts", Integer, default=0),
    Column("passesdecisives", Integer, default=0),
    Column("nbmatchesplayed", Integer, default=0),
    Column("cartonsjaunes", Integer, default=0),
    Column("cartonsrouges", Integer, default=0)
)

def init_db(engine):
    metadata.create_all(engine)

