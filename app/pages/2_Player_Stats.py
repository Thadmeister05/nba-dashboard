import streamlit as st
import pandas as pd
from nba_api.stats.static import players
from nba_api.stats.endpoints import playercareerstats

st.set_page_config(
    page_title = "Player Stats",
    page_icon = "👤",
    layout = "wide"
)

st.title("Player Stats")
st.markdown("---")

@st.cache_data
def get_all_players():
    return players.get_players()

all_players = get_all_players()
player_names = [p['full_name'] for p in all_players]

search_input = st.selectbox(
    "Search for a player",
    options = player_names,
    index = None,
    placeholder="e.g Jayson Tatum")

if search_input:
    matched_players = [p for p in all_players if p['full_name'] == search_input]
    
    if matched_players:
        player_id = matched_players[0]['id']
        career = playercareerstats.PlayerCareerStats(player_id = player_id)
        df = career.get_data_frames()[0]
        latest_season = df.tail(1)
        latest_season = latest_season[['SEASON_ID', 'TEAM_ABBREVIATION', 'GP', 'PTS', 'REB', 'AST', 'STL', 'BLK', 'FG_PCT', 'FG3_PCT', 'FT_PCT' ]].rename (columns = {
            'SEASON_ID' : 'Season',
            'TEAM_ABBREVIATION' : 'Team',
            'GP' : 'Games Played',
            'FG_PCT' : 'FG %',
            'FG3_PCT' : 'FG3 %',
            'FT_PCT' : 'FT %'
        }).reset_index(drop = True)
        st.title(matched_players[0]['full_name'])
        st.dataframe(latest_season)
    else:
        st.error("Player not found")
else:
    st.warning("Enter a player name")