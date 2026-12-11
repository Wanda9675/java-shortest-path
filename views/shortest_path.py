import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from cities import COORDS, EDGES
from dijkstra import build_graph, shortest_path

st.title("Shortest Path Between Two Cities on Java Island")
st.write("Select an origin city and a destination city to find the shortest route.")

city_list = sorted(build_graph(EDGES).keys())

left, right = st.columns(2)
origin = left.selectbox("Origin city", city_list, index=0)
destination = right.selectbox("Destination city", city_list, index=len(city_list) - 1)

if st.button("Find shortest path", type="primary"):
    if origin == destination:
        st.warning("The origin and destination are the same. Please choose two different cities.")
    else:
        total, route = shortest_path(EDGES, origin, destination)
        if total is None:
            st.error("There is no route connecting these two cities.")
        else:
            # 1. Road route result (Dijkstra)
            st.success(f"Shortest road distance: {total} km")
            st.write("Route: " + " → ".join(route))

            # 2. Displacement vector
            A = np.array(COORDS[origin])
            B = np.array(COORDS[destination])
            v = B - A
            magnitude = np.linalg.norm(v)
            magnitude_km = magnitude * 111

            st.subheader("Displacement vector")
            st.write(f"Origin point A ({origin}) = ({A[0]:.2f}, {A[1]:.2f})")
            st.write(f"Destination point B ({destination}) = ({B[0]:.2f}, {B[1]:.2f})")
            st.write(f"Vector v = B - A = ({v[0]:.2f}, {v[1]:.2f})")
            st.write(f"Magnitude |v| = {magnitude:.2f} degrees, approximately {magnitude_km:.0f} km in a straight line")

            # 3. Plot
            fig, ax = plt.subplots(figsize=(10, 4))
            fig.patch.set_facecolor("#0F172A")
            ax.set_facecolor("#1E293B")

            for city, (x, y) in COORDS.items():
                ax.scatter(x, y, color="#F1F5F9", zorder=3)
                ax.text(x, y + 0.12, city, color="#F1F5F9", fontsize=9, ha="center")

            xs = [COORDS[c][0] for c in route]
            ys = [COORDS[c][1] for c in route]
            ax.plot(xs, ys, color="#22D3EE", linewidth=2, label="Road route (Dijkstra)")

            ax.annotate(
                "",
                xy=(B[0], B[1]),
                xytext=(A[0], A[1]),
                arrowprops=dict(arrowstyle="->", color="#FB7185", lw=2.5),
            )
            ax.plot([], [], color="#FB7185", label="Displacement vector")

            ax.set_xlabel("Longitude (X)", color="#F1F5F9")
            ax.set_ylabel("Latitude (Y)", color="#F1F5F9")
            ax.tick_params(colors="#F1F5F9")
            ax.set_aspect("equal")
            ax.legend(loc="lower left")
            st.pyplot(fig)

with st.expander("View road data between cities"):
    table = pd.DataFrame(EDGES, columns=["City A", "City B", "Distance (km)"])
    st.dataframe(table)