Open Prosthetics Toolkit

An open-source engineering toolkit for Prosthetics and Orthotics.

Project Overview

Open Prosthetics Toolkit is a Python-based engineering project that provides computational tools for simplified biomechanical analysis and engineering calculations related to Prosthetics and Orthotics.

The project includes an interactive web interface built with Streamlit, along with automated tests for its computational functions.

Main Features

- Joint Moment: Calculate joint moment from applied force and perpendicular moment arm.
- Resultant Force: Calculate the magnitude and direction of a force from two perpendicular components.
- Mechanical Pressure: Calculate average pressure from applied force and contact area.
- 1D Center of Pressure: Calculate the force-weighted position along one axis.
- 2D Center of Pressure: Calculate the force-weighted coordinates in two dimensions.
- Visualization: Display measurement points and the calculated 2D Center of Pressure.

Technologies

- Python
- Streamlit
- NumPy
- Matplotlib
- Pytest
- GitHub Actions

Installation

Clone the repository:

git clone https://github.com/mustafakng02/open-prosthetics-toolkit.git
cd open-prosthetics-toolkit

Install dependencies:

pip install -r requirements.txt

Run the Application

streamlit run app.py

Run Tests

pytest -v

Project Status

Version 0.1.0 — Initial development.

The toolkit is intended for educational and engineering research purposes. Its calculations are simplified models and have not been established as clinically validated tools.

Limitations

- Does not replace clinical assessment.
- Does not provide patient-specific clinical recommendations.
- Does not replace experimental biomechanical validation.
- Does not perform advanced plantar pressure distribution analysis.

License

MIT License.
