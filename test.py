import pandas as pd
from nba_api.stats.endpoints import leagueleaders

leaders = leagueleaders.LeagueLeaders(season = '2023-24')
df = leaders.get_data_frames()[0]
print(df.head())