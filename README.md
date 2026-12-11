# StudentHub-ML | Pune Student Neighborhood Explorer

An interactive machine-learning project that analyzes Pune localities for student-oriented neighborhood comparison. It uses **StandardScaler**, **K-Means clustering**, **PCA visualization**, and a **Streamlit** dashboard with charts and an interactive Folium map.

## Features

- Explore locality-level PG rent, PG availability, colleges, food options, amenities and transport.
- Cluster localities using K-Means on 14 numerical features.
- Adjust the number of clusters (K) from the dashboard.
- Visualize clusters in two dimensions using PCA.
- Inspect cluster profiles and silhouette score.
- Filter localities by city/region, rent range and locality name.
- View mapped localities and download filtered data as CSV.

## Machine-learning workflow

1. Load the completed Pune locality dataset.
2. Select the 14 numerical input features.
3. Apply `StandardScaler` so features with different units are comparable.
4. Fit `KMeans` and assign a cluster label to each locality.
5. Calculate the silhouette score as a cluster-quality diagnostic.
6. Apply PCA with two components for visualization only.
7. Display the results in Streamlit and Folium.

**Important:** K-Means uses all 14 standardized features. PCA is used for a 2D visualization, not as a replacement for the clustering input. Latitude and longitude are used for the map, not as clustering features.

## Dataset setup

The completed Excel workbook is not bundled in this starter package because the final filled workbook was not available in the current file workspace. Add your completed dataset here:

`dataset/Pune_Student_Neighborhood_ML_Final_2026.xlsx`

The workbook must contain these columns:

- `Area`, `City`, `Pincode`, `Latitude`, `Longitude`
- `PG_Count`, `Avg_PG_Rent`, `College_Count`, `Mess_Count`, `Cafe_Count`
- `Restaurant_Count`, `Library_Count`, `Gym_Count`, `Hospital_Count`
- `Supermarket_Count`, `Park_Count`, `Bus_Stop_Count`
- `Metro_Distance_km`, `IT_Park_Distance_km`

The app checks for the completed file and displays a clear message if it is missing or incomplete.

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
StudentHub-ML/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── dataset/
│   └── README.md
└── screenshots/
    └── README.md
```

## Data transparency

PG rents and amenity counts should be treated as academic estimates unless independently verified. The silhouette score is **not model accuracy**. Cluster IDs are arbitrary group labels, not rankings of the best neighborhoods. Verify current rents, safety, commute and facilities before making accommodation decisions.

## Technologies

Python · Pandas · NumPy · Scikit-learn · K-Means · PCA · Streamlit · Plotly · Folium
