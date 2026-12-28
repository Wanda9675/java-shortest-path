import streamlit as st

st.title("Project Overview")

st.write(
    "MatrixLab is an interactive web application that helps users understand "
    "Linear Algebra through calculations and visualizations. It is built with "
    "Python and Streamlit."
)

st.subheader("Features")
st.markdown("""
- **Vector Operations:** addition, subtraction, scalar multiplication, dot product,
  cross product, magnitude, angle, and projection, with 2D/3D graphs.
- **Geometric Transformations:** rotation, scaling, reflection, shearing, and
  translation of an uploaded image, with the transformation matrix.
- **Shortest Path:** the shortest route between two cities on Java Island using
  Dijkstra's algorithm, with the displacement vector.
""")

st.subheader("How to Use")
st.markdown("""
1. Choose a menu in the sidebar.
2. Select an operation, a transformation, or two cities.
3. Enter the values, upload an image, or adjust the sliders.
4. Read the result and observe the visualization.
""")