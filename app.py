import streamlit as st

st.set_page_config(page_title="MatrixLab", page_icon="🧮", layout="wide")

pages = [
    st.Page("views/team.py", title="Team Profiles", icon=":material/groups:", default=True),
    st.Page("views/overview.py", title="Project Overview", icon=":material/description:"),
    st.Page("views/shortest_path.py", title="Shortest Path", icon=":material/route:"),
    st.Page("views/vector_operations.py", title="Vector Operations", icon=":material/arrow_outward:"),
    st.Page("views/transformations.py", title="Geometric Transformations", icon=":material/transform:"),
]

with st.sidebar:
    st.markdown("### MatrixLab")
    st.caption("Linear Algebra Final Project")

page = st.navigation(pages)
page.run()
