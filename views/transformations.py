import numpy as np
import streamlit as st
from PIL import Image, ImageOps

st.title("Geometric Transformations")

file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
if file is None:
    st.caption("Showing a sample image. Upload your own image to replace it.")
    file = "test_image.png"

img = ImageOps.exif_transpose(Image.open(file)).convert("RGBA")
img.thumbnail((800, 800))
w, h = img.size

kind = st.selectbox("Choose transformation",
                    ["Rotation", "Scaling", "Reflection", "Shearing", "Translation"])

M = np.eye(3)
if kind == "Rotation":
    angle = st.slider("Angle (degrees, counter-clockwise)", -180, 180, 45)
    t = np.radians(angle)
    M[:2, :2] = [[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]
elif kind == "Scaling":
    sx = st.slider("Scale X", 0.1, 3.0, 0.5)
    sy = st.slider("Scale Y", 0.1, 3.0, 0.5)
    M[0, 0], M[1, 1] = sx, sy
elif kind == "Reflection":
    axis = st.selectbox("Reflect about", ["X-axis", "Y-axis", "Line y = x", "Origin"])
    M[:2, :2] = {"X-axis": [[1, 0], [0, -1]],
                 "Y-axis": [[-1, 0], [0, 1]],
                 "Line y = x": [[0, 1], [1, 0]],
                 "Origin": [[-1, 0], [0, -1]]}[axis]
elif kind == "Shearing":
    M[0, 1] = st.slider("Shear X", -1.0, 1.0, 0.3)
    M[1, 0] = st.slider("Shear Y", -1.0, 1.0, 0.0)
    if abs(1 - M[0, 1] * M[1, 0]) < 0.05:
        st.error("This shear flattens the image. Please change the values.")
        st.stop()
else:
    M[0, 2] = st.slider("Translate X (pixels, right is positive)", -w, w, w // 4)
    M[1, 2] = st.slider("Translate Y (pixels, up is positive)", -h, h, h // 4)

st.subheader("Transformation Matrix")
rows = r" \\ ".join(" & ".join(f"{v:.2f}" for v in row) for row in M)
st.latex(r"M = \begin{bmatrix}" + rows + r"\end{bmatrix}")
st.caption("Homogeneous coordinates (3x3). The origin is at the image centre.")

# Convert between math coordinates (centre, y up) and pixel coordinates
P = np.array([[1, 0, w / 2], [0, -1, h / 2], [0, 0, 1]])
inverse = np.linalg.inv(P @ M @ np.linalg.inv(P))
result = img.transform((w, h), Image.Transform.AFFINE,
                       data=inverse[:2].flatten(),
                       resample=Image.Resampling.BILINEAR)

left, right = st.columns(2)
left.subheader("Original Image")
left.image(img)
right.subheader("Transformed Image")
right.image(result)