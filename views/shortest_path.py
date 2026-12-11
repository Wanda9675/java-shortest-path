import pandas as pd
import streamlit as st

from cities import EDGES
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
            st.success(f"Jarak terpendek: {total} km")
            st.write("Rute: " + " → ".join(rute))

with st.expander("Lihat data jalan antar kota"):
    tabel = pd.DataFrame(EDGES, columns=["Kota A", "Kota B", "Jarak (km)"])
    st.dataframe(tabel)