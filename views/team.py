import os

import streamlit as st
from PIL import Image, ImageOps

st.title("Team Member Profiles")
st.write("Meet the team behind this project.")

members = [
       ("Kartika Galih Febrianti", "photos/kartika.jpeg"),
    ("Muhammad Zulfiqrah Nur Ashar", "photos/zulfiqrah.jpeg"),
    ("Wanda Fajriaty Bahi", "photos/wanda.jpeg"),
]

for col, (name, photo) in zip(st.columns(3), members):
    with col.container(border=True):
        if os.path.exists(photo):
            img = ImageOps.exif_transpose(Image.open(photo))
            st.image(ImageOps.fit(img, (500, 600), centering=(0.5, 0.2)), use_container_width=True)
        else:
            st.info("Photo not found")
        st.subheader(name)