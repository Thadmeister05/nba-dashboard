import streamlit as st

st.set_page_config(
    page_title = "NBA Stat Tracker",
    page_icon = "🏀",
    layout = "wide"
)

st.title("NBA Stat Tracker")

st.markdown("---")

st.markdown("""
### What you can do here:
- 📊 **Team Rankings** — View current standings and team performance
- 👤 **Player Stats** — Search any player and view their season averages
- ⚔️ **Player Comparison** — Compare two players side by side
- 🏆 **Leaderboards** — See who leads the league in every stat category
""")

st.markdown("---")
st.caption("Data sourced from the NBA Stats API via nba_api")