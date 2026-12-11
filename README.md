# StudentHub | Pune Student Neighborhood Explorer

An interactive machine-learning dashboard for comparing Pune localities from a student-housing perspective. It analyzes PG availability and rent, colleges, food facilities, amenities, and transport access.

## Highlights
- K-Means clustering using 14 numerical locality features.
- StandardScaler preprocessing for features with different units.
- PCA projection for 2D cluster visualization.
- Silhouette score as a clustering-quality diagnostic (not model accuracy).
- Streamlit dashboard with overview charts, locality filters, ML analysis, and an interactive Pune map.

## Machine-learning workflow
1. Load and validate the locality input file.
2. Select 14 numerical features.
3. Standardize them using `StandardScaler`.
4. Fit K-Means and assign cluster labels.
5. Evaluate cluster separation using the silhouette score.
6. Apply PCA with two components for visualization only.

**Important:** K-Means uses the standardized input features. PCA is only used for 2D visualization. Latitude and longitude are used for mapping, not as clustering inputs. Cluster IDs are arbitrary groups, not rankings of the best neighborhoods.

## Input file
The completed Excel workbook is not stored in this repository. To run the dashboard, place `Pune_Student_Neighborhood_ML_Final_2026.xlsx` in the same folder as `app.py`. The app also accepts `Pune_Student_Neighborhood_Realistic_2026.xlsx` or `pune_student_neighborhoods.csv` in that same folder.

The file must contain the required locality, coordinates, PG/rent, college, food, amenity, and transport columns listed in `app.py`. Treat rents and amenity counts as estimates unless independently verified.

## Run locally (Windows PowerShell)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Project structure
```text
StudentHub/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies
Python · Pandas · NumPy · Scikit-learn · K-Means · PCA · Streamlit · Plotly · Folium
