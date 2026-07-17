import streamlit as st
import pandas as pd
from nba_api.stats.endpoints import leaguestandingsv3

st.set_page_config (
    page_title = "Team Rankings",
    page_icon = "📊",
    layout = "wide"
)

st.title("Team Rankings")
st.markdown("---")

with st.spinner("Loading standings..."):
    standings = leaguestandingsv3.LeagueStandingsV3(season = '2025-26')
    df = standings.get_data_frames()[0]
    
east = df[df['Conference'] == 'East'][['TeamName', 'WINS', 'LOSSES', 'WinPCT', 'HOME', 'ROAD', 'L10', 'CurrentStreak']].sort_values('WINS', ascending=False).rename(columns = {
    'TeamName' : 'Team',
    'WinPCT' : 'Win %',
    'HOME' : 'Home Record',
    'ROAD' : 'Away Record',
    'L10' : 'Last 10',
    'CurrentStreak' : 'Streak'
}).reset_index(drop = True)
west = df[df['Conference'] == 'West'][['TeamName', 'WINS', 'LOSSES', 'WinPCT', 'HOME', 'ROAD', 'L10', 'CurrentStreak']].sort_values('WINS', ascending=False).rename(columns = {
    'TeamName' : 'Team',
    'WinPCT' : 'Win %',
    'HOME' : 'Home Record',
    'ROAD' : 'Away Record',
    'L10' : 'Last 10',
    'CurrentStreak' : 'Streak'
}).reset_index(drop = True)

west.index += 1
east.index += 1

east = east.sort_values('WINS', ascending = False)
west = west.sort_values('WINS', ascending = False)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Western Conference")
    st.dataframe(west)
    
with col2:
    st.subheader("Eastern Conference")
    st.dataframe(east)
    

    
