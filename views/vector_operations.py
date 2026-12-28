import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.title("Vector Operations and Visualization")

operation = st.selectbox("Choose operation", [
    "Vector Addition", "Vector Subtraction", "Scalar Multiplication",
    "Dot Product", "Cross Product", "Vector Magnitude",
    "Angle Between Two Vectors", "Vector Projection"])

if operation == "Cross Product":
    n = 3
    st.info("Cross product uses 3D vectors.")
else:
    n = 3 if st.radio("Dimension", ["2D", "3D"], horizontal=True) == "3D" else 2


def vector_input(name, default):
    cols = st.columns(n)
    return np.array([cols[i].number_input(
        f"{name} ({'xyz'[i]})", value=float(default[i]), key=f"{name}{i}")
        for i in range(n)])


def fmt(v):
    return "(" + ", ".join(f"{x:.2f}" for x in v) + ")"


a = vector_input("A", [3, 2, 1])
zero = np.zeros(n)
arrows = [(zero, a, "A", "blue")]

if operation == "Scalar Multiplication":
    k = st.number_input("Scalar k", value=2.0)
    result = k * a
    st.success(f"kA = {k:.2f} x {fmt(a)} = {fmt(result)}")
    arrows.append((zero, result, "kA", "red"))
else:
    b = vector_input("B", [1, 3, 2])
    arrows.append((zero, b, "B", "green"))
    dot = np.dot(a, b)
    len_a, len_b = np.linalg.norm(a), np.linalg.norm(b)

    if operation == "Vector Addition":
        st.success(f"A + B = {fmt(a)} + {fmt(b)} = {fmt(a + b)}")
        arrows += [(a, b, "B from head of A", "orange"),
                   (zero, a + b, "A + B", "red")]
    elif operation == "Vector Subtraction":
        st.success(f"A - B = {fmt(a)} - {fmt(b)} = {fmt(a - b)}")
        arrows += [(b, a - b, "from B to A", "orange"),
                   (zero, a - b, "A - B", "red")]
    elif operation == "Dot Product":
        terms = " + ".join(f"({x:.2f})({y:.2f})" for x, y in zip(a, b))
        st.success(f"A · B = {terms} = {dot:.2f}")
    elif operation == "Cross Product":
        c = np.cross(a, b)
        st.latex(r"A \times B = (a_yb_z-a_zb_y,\ a_zb_x-a_xb_z,\ a_xb_y-a_yb_x)")
        st.success(f"A x B = {fmt(c)}")
        arrows.append((zero, c, "A x B", "red"))
    elif operation == "Vector Magnitude":
        st.latex(r"|A| = \sqrt{\sum a_i^2}")
        st.success(f"|A| = {len_a:.2f}, |B| = {len_b:.2f}")
    elif operation == "Angle Between Two Vectors":
        if len_a == 0 or len_b == 0:
            st.error("The angle is undefined for a zero vector.")
        else:
            angle = np.degrees(np.arccos(np.clip(dot / (len_a * len_b), -1, 1)))
            st.latex(r"\theta = \cos^{-1}\left(\frac{A \cdot B}{|A||B|}\right)")
            st.success(f"Angle = {angle:.2f} degrees")
    elif operation == "Vector Projection":
        if len_b == 0:
            st.error("B must not be a zero vector.")
        else:
            proj = dot / len_b**2 * b
            st.latex(r"proj_B A = \frac{A \cdot B}{|B|^2}B")
            st.success(f"Projection of A onto B = {fmt(proj)}")
            arrows.append((zero, proj, "Projection", "red"))

points = np.array([p for s, v, _, _ in arrows for p in (s, s + v)])
limit = max(np.abs(points).max(), 1) * 1.2

fig = plt.figure(figsize=(6, 6))
ax = fig.add_subplot(projection="3d" if n == 3 else None)
for start, vec, label, color in arrows:
    if n == 2:
        ax.quiver(*start, *vec, angles="xy", scale_units="xy", scale=1,
                  color=color, label=label)
    else:
        ax.quiver(*start, *vec, color=color, label=label,
                  arrow_length_ratio=0.1)

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_xlabel("X")
ax.set_ylabel("Y")
if n == 3:
    ax.set_zlim(-limit, limit)
    ax.set_zlabel("Z")
else:
    ax.set_aspect("equal")
    ax.grid(True)
ax.legend()
st.pyplot(fig)
plt.close(fig)