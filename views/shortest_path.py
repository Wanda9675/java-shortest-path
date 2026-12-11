import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from cities import COORDS, EDGES
from dijkstra import build_graph, shortest_path

st.title("Shortest Path Between Two Cities on Java Island")
st.write("Pilih kota asal dan kota tujuan untuk mencari rute terpendek.")

daftar_kota = sorted(build_graph(EDGES).keys())

kiri, kanan = st.columns(2)
asal = kiri.selectbox("Kota asal", daftar_kota, index=0)
tujuan = kanan.selectbox("Kota tujuan", daftar_kota, index=len(daftar_kota) - 1)

if st.button("Cari rute terpendek", type="primary"):
    if asal == tujuan:
        st.warning("Kota asal dan tujuan sama. Pilih dua kota yang berbeda.")
    else:
        total, rute = shortest_path(EDGES, asal, tujuan)
        if total is None:
            st.error("Tidak ada jalur yang menghubungkan kedua kota.")
        else:
            # 1. Hasil rute jalan (Dijkstra)
            st.success(f"Jarak rute terpendek lewat jalan: {total} km")
            st.write("Rute: " + " → ".join(rute))

            # 2. Hitung vektor perpindahan
            A = np.array(COORDS[asal])
            B = np.array(COORDS[tujuan])
            v = B - A
            besar = np.linalg.norm(v)
            besar_km = besar * 111

            st.subheader("Vektor perpindahan")
            st.write(f"Titik asal A ({asal}) = ({A[0]:.2f}, {A[1]:.2f})")
            st.write(f"Titik tujuan B ({tujuan}) = ({B[0]:.2f}, {B[1]:.2f})")
            st.write(f"Vektor v = B - A = ({v[0]:.2f}, {v[1]:.2f})")
            st.write(f"Magnitudo |v| = {besar:.2f} derajat, kira-kira {besar_km:.0f} km garis lurus")

            # 3. Gambar
            fig, ax = plt.subplots(figsize=(10, 4))
            fig.patch.set_facecolor("#0F172A")
            ax.set_facecolor("#1E293B")

            for kota, (x, y) in COORDS.items():
                ax.scatter(x, y, color="#F1F5F9", zorder=3)
                ax.text(x, y + 0.12, kota, color="#F1F5F9", fontsize=9, ha="center")

            xs = [COORDS[k][0] for k in rute]
            ys = [COORDS[k][1] for k in rute]
            ax.plot(xs, ys, color="#22D3EE", linewidth=2, label="Rute jalan (Dijkstra)")

            ax.annotate(
                "",
                xy=(B[0], B[1]),
                xytext=(A[0], A[1]),
                arrowprops=dict(arrowstyle="->", color="#FB7185", lw=2.5),
            )
            ax.plot([], [], color="#FB7185", label="Vektor perpindahan")

            ax.set_xlabel("Bujur (X)", color="#F1F5F9")
            ax.set_ylabel("Lintang (Y)", color="#F1F5F9")
            ax.tick_params(colors="#F1F5F9")
            ax.set_aspect("equal")
            ax.legend(loc="lower left")
            st.pyplot(fig)

with st.expander("Lihat data jalan antar kota"):
    tabel = pd.DataFrame(EDGES, columns=["Kota A", "Kota B", "Jarak (km)"])
    st.dataframe(tabel)