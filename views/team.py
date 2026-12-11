import streamlit as st

TEAM = [
    "Kartika Galih Febrianti",
    "Muhammad Zulfiqrah Nur Ashar",
    "Wanda Fajriaty Bahi",
]

st.title("Team Member Profiles")
st.write("Meet the team behind this project.")

cols = st.columns(len(TEAM))

for col, name in zip(cols, TEAM):
    with col:
        with st.container(border=True):
            st.subheader(name)