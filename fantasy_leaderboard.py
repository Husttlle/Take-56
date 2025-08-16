
import streamlit as st
import pandas as pd
import random
from datetime import datetime

# Fantasy team assignments
teams = [
    {"fantasy": "The Allen Wrench", "nfl": "MIN"},
    {"fantasy": "Dusted RBs Retirement Home", "nfl": "TB"},
    {"fantasy": "Yeah I Suck at Fantasy Football", "nfl": "BAL"},
    {"fantasy": "Big Penix Energy", "nfl": "GB"},
    {"fantasy": "Really Bad Replacements", "nfl": "NE"},
    {"fantasy": "Roy The Rocket", "nfl": "LAC"},
    {"fantasy": "Bumbling Idiots", "nfl": "PHI"},
    {"fantasy": "Onii Chan", "nfl": "HOU"},
    {"fantasy": "Hall Too Well (20 Min Version)", "nfl": "NYG"},
    {"fantasy": "Buddy Boyz Dexter", "nfl": "SF"},
    {"fantasy": "Malachis Mauraders", "nfl": "CLE"},
    {"fantasy": "Came and Wentz", "nfl": "LV"}
]

# Simulate or fetch live yardage (replace with API in production)
def get_yardage():
    return [{"fantasy": t["fantasy"], "nfl": t["nfl"], "yards": random.randint(100, 400)} for t in teams]

# Trash talk and highlights (can be enhanced with database)
if "trash_talk" not in st.session_state:
    st.session_state.trash_talk = []
if "highlights" not in st.session_state:
    st.session_state.highlights = []

# Title
st.markdown("<h1 style='text-align: center;'>🏆 Battle of the Sexes Shootout</h1>", unsafe_allow_html=True)

# Layout
col1, col2, col3 = st.columns([1.2, 2.5, 1.3])

# Trash Talk Box
with col1:
    st.markdown("### 💬 Trash Talk")
    for jab in st.session_state.trash_talk[-5:]:
        st.markdown(f"- {jab}")
    jab_input = st.text_input("Send a jab...", key="jab_input")
    if jab_input:
        st.session_state.trash_talk.append(jab_input)
        st.experimental_rerun()

# Yardage Leaderboard
with col2:
    st.markdown("### Live Yardage Leaderboard")
    yardage_data = pd.DataFrame(get_yardage())
    yardage_data = yardage_data.sort_values(by="yards", ascending=False).reset_index(drop=True)
    for idx, row in yardage_data.iterrows():
        medal = "🥇" if idx == 0 else "🥈" if idx == 1 else "🥉" if idx == 2 else ""
        st.markdown(f"{medal} **{row['fantasy']} ({row['nfl']})** – {row['yards']} yards")
        st.progress(row['yards'] / 400)

# Big Plays Box
with col3:
    st.markdown("### 🚀 Big Plays")
    for ts, highlight in reversed(st.session_state.highlights[-5:]):
        st.markdown(f"**{ts}** - {highlight}")
    # Simulate a big play
    if random.random() < 0.1:
        team = random.choice(teams)
        play = f"{team['nfl']}: {random.randint(20, 45)} yd play"
        st.session_state.highlights.append((datetime.now().strftime('%H:%M'), play))
