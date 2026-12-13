
import streamlit as st
import matplotlib.pyplot as plt
from main import calculate_joint_moment
from forces import calculate_resultant_force
from loading import calculate_load
from cop import calculate_center_of_pressure
from cop_2d import calculate_center_of_pressure_2d

st.set_page_config(
    page_title="Open Prosthetics Toolkit",
    page_icon="⚙️",
    layout="wide"
)

st.title("Open Prosthetics Engineering Toolkit")

st.markdown(
    "Engineering and biomechanical calculation tools "
    "for Prosthetics and Orthotics."
)

st.sidebar.header("Engineering Tools")

tool = st.sidebar.selectbox(
    "Select Calculation",
    [
        "Joint Moment",
        "Resultant Force",
        "Mechanical Pressure",
        "Center of Pressure",
        "2D Center of Pressure"
    ]
)

if tool == "Joint Moment":
    st.header("Joint Moment Calculator")

    force = st.number_input(
        "Applied Force (N)", value=100.0
    )
    arm = st.number_input(
        "Moment Arm (m)", value=0.05
    )

    if st.button("Calculate Moment"):
        result = calculate_joint_moment(force, arm)
        st.success(f"Joint Moment: {result:.3f} N.m")


elif tool == "Resultant Force":
    st.header("Resultant Force Calculator")

    fx = st.number_input("Horizontal Force (N)", value=30.0)
    fy = st.number_input("Vertical Force (N)", value=40.0)

    if st.button("Calculate Resultant"):
        magnitude, angle = calculate_resultant_force(fx, fy)

        st.success(f"Resultant Force: {magnitude:.3f} N")
        st.info(f"Direction: {angle:.3f} degrees")


elif tool == "Mechanical Pressure":
    st.header("Mechanical Pressure Calculator")

    force = st.number_input("Applied Force (N)", value=700.0)
    area = st.number_input("Contact Area (m²)", value=0.014)

    if st.button("Calculate Pressure"):
        try:
            pressure = calculate_load(force, area)
            st.success(f"Pressure: {pressure:.2f} Pa")
            st.info(f"Pressure: {pressure / 1000:.2f} kPa")
        except ValueError as error:
            st.error(str(error))


elif tool == "Center of Pressure":
    st.header("Center of Pressure Calculator")

    count = st.number_input(
        "Number of Measurement Points",
        min_value=1,
        max_value=20,
        value=3
    )

    forces = []
    positions = []

    for i in range(int(count)):
        col1, col2 = st.columns(2)

        with col1:
            forces.append(
                st.number_input(
                    f"Force {i + 1} (N)",
                    value=100.0,
                    key=f"force_{i}"
                )
            )

        with col2:
            positions.append(
                st.number_input(
                    f"Position {i + 1} (m)",
                    value=0.02 * (i + 1),
                    key=f"position_{i}"
                )
            )

    if st.button("Calculate Center of Pressure"):
        try:
            cop = calculate_center_of_pressure(
                forces, positions
            )
            st.success(f"Center of Pressure: {cop:.4f} m")
        except ValueError as error:
            st.error(str(error))


elif tool == "2D Center of Pressure":
    st.header("2D Center of Pressure Calculator")

    count = st.number_input(
        "Number of Measurement Points",
        min_value=1,
        max_value=20,
        value=3,
        key="cop2d_count"
    )

    forces = []
    positions = []

    for i in range(int(count)):
        st.subheader(f"Measurement Point {i + 1}")

        col1, col2, col3 = st.columns(3)

        with col1:
            forces.append(
                st.number_input(
                    "Force (N)",
                    value=100.0,
                    key=f"cop2d_f_{i}"
                )
            )

        with col2:
            x = st.number_input(
                "X Position (m)",
                value=0.02 * (i + 1),
                key=f"cop2d_x_{i}"
            )

        with col3:
            y = st.number_input(
                "Y Position (m)",
                value=0.01 * (i + 1),
                key=f"cop2d_y_{i}"
            )

        positions.append((x, y))

    if st.button("Calculate 2D CoP"):
        try:
            cop_x, cop_y = calculate_center_of_pressure_2d(
                forces, positions
            )

            st.success(f"CoP X: {cop_x:.4f} m")
            st.success(f"CoP Y: {cop_y:.4f} m")
            fig, ax = plt.subplots(figsize=(8, 6))

            x_values = [p[0] for p in positions]
            y_values = [p[1] for p in positions]

            ax.scatter(
                x_values,
                y_values,
                label="Measurement Points",
                marker="o",
                s=80
            )

            ax.scatter(
                cop_x,
                cop_y,
                label="Center of Pressure",
                marker="*",
                s=250
            )

            ax.set_xlabel("X Position (m)")
            ax.set_ylabel("Y Position (m)")
            ax.set_title("2D Center of Pressure Analysis")

            ax.grid(True)
            ax.legend()
            ax.set_aspect("equal", adjustable="datalim")

            st.pyplot(fig)
            plt.close(fig)
        except ValueError as error:
            st.error(str(error))

st.divider()

st.caption(
    "Open Prosthetics Engineering Toolkit | "
    "Open-source engineering project"
  )
st.sidebar.markdown("---")
st.sidebar.subheader("About")

st.sidebar.write(
    "Open Prosthetics Toolkit is an engineering "
    "calculation tool designed for educational "
    "and research purposes in Prosthetics and Orthotics."
)

st.sidebar.caption("Version 0.1.0")
