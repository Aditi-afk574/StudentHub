# StudentHub | Pune Student Neighborhood Explorer

An interactive machine-learning dashboard for comparing Pune localities from a student-housing perspective. It explores PG availability and rent, colleges, food facilities, amenities, and transport access.

## Highlights
- K-Means clustering using 14 numerical locality features.
- StandardScaler preprocessing for features with different units.
- PCA projection for 2D cluster visualization.
- Silhouette score as a clustering-quality diagnostic (not model accuracy).
- Interactive Streamlit dashboard with charts, filters, locality map, and CSV export.

## Screenshot
![Pune locality map](screenshots/pune-locality-map.jpg)

## Machine-learning workflow
1. Load and validate the Pune locality dataset.
2. Select the 14 numerical input features.
3. Standardize them using `StandardScaler`.
4. Fit K-Means and assign cluster labels.
5. Evaluate cluster separation using the silhouette score.
6. Apply PCA with two components for visualization only.
7. Display cluster profiles and locality information in Streamlit.

**Important:** K-Means uses the standardized input features. PCA is only used for 2D visualization. Latitude and longitude are used for mapping, not as clustering inputs. Cluster IDs are arbitrary groups, not rankings of the best neighborhoods.

## Dataset
Place your completed workbook at:

`dataset/Pune_Student_Neighborhood_ML_Final_2026.xlsx`

The workbook should contain locality identifiers, latitude/longitude, PG rent and counts, college and amenity counts, and transport-distance features required by `app.py`.

The final filled workbook was not available in the project workspace when this README was updated, so it is not included. PG rents and amenity counts should be treated as academic estimates unless independently verified; do not describe them as official or real-time values.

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
├── .gitignore
├── dataset/
│   └── README.md
└── screenshots/
    ├── pune-locality-map.jpg
    └── README.md
```

## Technologies
Python · Pandas · NumPy · Scikit-learn · K-Means · PCA · Streamlit · Plotly · Folium
