import pandas as pd
import os
from sqlalchemy import insert
from db_connection import get_engine, init_db, competition, saison, equipe, joueur, statistiquejoueur, resultatmatch

def insert_team_data():
    engine = get_engine()
    # init_db(engine)
    
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "cleaned")
    teams = os.listdir(data_path)
    
    with engine.begin() as conn:
        
        comp_result = conn.execute(insert(competition).values(nomcompetition="Premier League"))
        comp_id = comp_result.inserted_primary_key[0]

        
        season_result = conn.execute(insert(saison).values(annee="2024-2025"))
        season_id = season_result.inserted_primary_key[0]

        match_counter = 1  

        for team_name in teams:
            print(f"Processing {team_name}...")

            
            team_result = conn.execute(insert(equipe).values(
                nomequipe=team_name,
                idcompetition=comp_id,
                idsaison=season_id
            ))
            team_id = team_result.inserted_primary_key[0]

            # Insert players and their statistics one by one
            players_file = os.path.join(data_path, team_name, "players_clean.csv")
            df_players = pd.read_csv(players_file)
            
            for _, player in df_players.iterrows():
                # Insert player
                player_result = conn.execute(insert(joueur).values(
                    nomjoueur=player['Player'],
                    position=player['Pos'],
                    nationalite=player['Nation'],
                    id_equipe=team_id
                ))
                player_id = player_result.inserted_primary_key[0]
                
                # Insert player statistics
                conn.execute(insert(statistiquejoueur).values(
                    idjoueur=player_id,
                    buts=int(player['Gls']) if pd.notna(player['Gls']) else 0,
                    passesdecisives=int(player['Ast']) if pd.notna(player['Ast']) else 0,
                    nbmatchesplayed=int(player['MP']) if pd.notna(player['MP']) else 0,
                    cartonsjaunes=int(player['CrdY']) if pd.notna(player['CrdY']) else 0,
                    cartonsrouges=int(player['CrdR']) if pd.notna(player['CrdR']) else 0
                ))

            
            matches_file = os.path.join(data_path, team_name, "matches_clean.csv")
            df_matches = pd.read_csv(matches_file)

            matches_to_insert = []
            for _, match in df_matches.iterrows():
                goals_for = int(match['GF']) if pd.notna(match['GF']) else 0
                goals_against = int(match['GA']) if pd.notna(match['GA']) else 0

                if goals_for > goals_against:
                    result = "Victoire"
                elif goals_for < goals_against:
                    result = "Défaite"
                else:
                    result = "Nul"

                matches_to_insert.append({
                    "idmatch": match_counter,
                    "idequipe": team_id,
                    "butsmarques": goals_for,
                    "butsconcedes": goals_against,
                    "resultat": result
                })
                match_counter += 1

            conn.execute(resultatmatch.insert(), matches_to_insert)

    print("Data insertion completed successfully!")

if __name__ == "__main__":
    insert_team_data()
