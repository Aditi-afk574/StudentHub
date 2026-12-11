from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA
import folium
from folium.plugins import Fullscreen
from streamlit_folium import st_folium

st.set_page_config(page_title="StudentHub | Pune Neighborhood Explorer", page_icon="🏡", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
FEATURES = [
    "PG_Count", "Avg_PG_Rent", "College_Count", "Mess_Count", "Cafe_Count",
    "Restaurant_Count", "Library_Count", "Gym_Count", "Hospital_Count",
    "Supermarket_Count", "Park_Count", "Bus_Stop_Count",
    "Metro_Distance_km", "IT_Park_Distance_km"
]
REQUIRED = ["Area", "City", "Pincode", "Latitude", "Longitude"] + FEATURES

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;color:#172b4d;}
.stApp {background:linear-gradient(180deg,#f5f8ff 0%,#f8fafc 45%,#fff 100%);}
.block-container {max-width:1450px;padding-top:1.5rem;padding-bottom:2rem;}
[data-testid="stSidebar"] {background:#f0f5ff;border-right:1px solid #dfe8f5;}
.hero {padding:2.2rem 2.4rem;border-radius:24px;color:white;background:linear-gradient(125deg,#102a43,#174a72 52%,#2879a8);box-shadow:0 18px 45px rgba(23,74,114,.18);margin-bottom:1.5rem;}
.hero,.hero p,.hero h1 {color:#fff!important;}
.hero .kicker {color:#c8ecff;font-size:.76rem;font-weight:800;letter-spacing:.15em;text-transform:uppercase;}
.hero h1 {font-family:'Manrope',sans-serif;font-size:clamp(2rem,4vw,3.1rem);margin:.45rem 0;}
.hero p {max-width:850px;line-height:1.6;margin:0;}
div[data-testid="stMetric"] {background:white;border:1px solid #e3eaf3;border-radius:15px;padding:.8rem 1rem;}
.eyebrow {color:#2879a8;font-size:.76rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;}
.footer {text-align:center;color:#7a8998;font-size:.85rem;padding-top:1rem;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    candidates = [
        BASE_DIR / "dataset" / "Pune_Student_Neighborhood_ML_Final_2026.xlsx",
        BASE_DIR / "Pune_Student_Neighborhood_ML_Final_2026.xlsx",
        BASE_DIR / "dataset" / "Pune_Student_Neighborhood_Realistic_2026.xlsx",
        BASE_DIR / "Pune_Student_Neighborhood_Realistic_2026.xlsx",
        BASE_DIR / "dataset" / "pune_student_neighborhoods.csv",
    ]
    for path in candidates:
        if path.exists():
            if path.suffix.lower() == ".csv":
                data = pd.read_csv(path)
            else:
                data = pd.read_excel(path)
            missing = [c for c in REQUIRED if c not in data.columns]
            if missing:
                raise ValueError("Dataset is missing columns: " + ", ".join(missing))
            for col in FEATURES + ["Latitude", "Longitude"]:
                data[col] = pd.to_numeric(data[col], errors="coerce")
            data = data.dropna(subset=REQUIRED).copy()
            if len(data) < 3:
                raise ValueError("Dataset has fewer than 3 complete locality records. Add the completed 154-row dataset.")
            return data
    raise FileNotFoundError(
        "Completed dataset not found. Add your Excel workbook to the dataset/ folder and name it "
        "'Pune_Student_Neighborhood_ML_Final_2026.xlsx'. See README.md."
    )

@st.cache_data
def run_clustering(data, k):
    x = StandardScaler().fit_transform(data[FEATURES])
    model = KMeans(n_clusters=k, random_state=42, n_init=20)
    labels = model.fit_predict(x)
    score = silhouette_score(x, labels) if len(np.unique(labels)) > 1 else float("nan")
    coords = PCA(n_components=2, random_state=42).fit_transform(x)
    result = data.copy()
    result["Cluster"] = labels
    result["PCA_1"], result["PCA_2"] = coords[:, 0], coords[:, 1]
    return result, score

try:
    raw = load_data()
except Exception as exc:
    st.markdown("""
    <div class="hero"><div class="kicker">StudentHub · Pune</div>
    <h1>Find your place in Pune.</h1>
    <p>Explore student neighborhoods using machine learning, locality data and interactive maps.</p></div>
    """, unsafe_allow_html=True)
    st.error(str(exc))
    st.info("The app code is ready. Place your completed Excel dataset in the dataset folder, then restart Streamlit.")
    st.stop()

with st.sidebar:
    st.header("Explore Pune")
    k = st.slider("Number of clusters (K)", 2, min(6, max(2, len(raw)-1)), 2)
    cities = sorted(raw["City"].dropna().astype(str).unique())
    selected_cities = st.multiselect("City / region", cities, default=cities)
    rent_min, rent_max = int(raw["Avg_PG_Rent"].min()), int(raw["Avg_PG_Rent"].max())
    rent_range = st.slider("Average PG rent (₹/month)", rent_min, rent_max, (rent_min, rent_max), step=500)
    search = st.text_input("Search locality", placeholder="e.g. Aundh, Baner")

clustered, sil = run_clustering(raw, k)
view = clustered[clustered["City"].astype(str).isin(selected_cities)]
view = view[view["Avg_PG_Rent"].between(*rent_range)]
if search.strip():
    view = view[view["Area"].astype(str).str.contains(search.strip(), case=False, na=False)]
if view.empty:
    st.warning("No localities match the selected filters.")
    st.stop()

st.markdown("""
<div class="hero"><div class="kicker">Your next chapter starts here</div>
<h1>Find your place in Pune.</h1>
<p>Compare student neighborhoods by PG affordability, colleges, food facilities, amenities and transport.
Use K-Means clustering to discover localities with similar characteristics.</p></div>
""", unsafe_allow_html=True)

a,b,c,d = st.columns(4)
a.metric("Localities in view", f"{len(view):,}")
b.metric("Average PG rent", f"₹{view['Avg_PG_Rent'].mean():,.0f}")
c.metric("ML input features", str(len(FEATURES)))
d.metric("Silhouette score", f"{sil:.3f}" if np.isfinite(sil) else "N/A",
         help="Cluster quality diagnostic, not model accuracy.")

overview, ml, map_tab, data_tab = st.tabs(["📊 Overview", "🧠 ML Analysis", "📍 Pune Map", "📋 Dataset"])
with overview:
    left, right = st.columns(2)
    with left:
        fig = px.histogram(view, x="Avg_PG_Rent", nbins=18, title="Average PG rent distribution",
                           labels={"Avg_PG_Rent":"Average PG rent (₹)"}, color_discrete_sequence=["#2879a8"])
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.scatter(view, x="College_Count", y="Avg_PG_Rent", size="PG_Count",
                         color=view["Cluster"].astype(str), hover_name="Area",
                         title="PG rent vs college availability",
                         labels={"College_Count":"Colleges","Avg_PG_Rent":"Average PG rent (₹)","color":"Cluster"})
        st.plotly_chart(fig, use_container_width=True)
    left, right = st.columns(2)
    with left:
        top = view.nlargest(10, "PG_Count").sort_values("PG_Count")
        fig = px.bar(top, x="PG_Count", y="Area", orientation="h", title="Localities with highest PG count")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        top = view.nlargest(10, "College_Count").sort_values("College_Count")
        fig = px.bar(top, x="College_Count", y="Area", orientation="h", title="Localities with most colleges")
        st.plotly_chart(fig, use_container_width=True)

with ml:
    st.markdown('<div class="eyebrow">Machine learning results</div>', unsafe_allow_html=True)
    st.subheader("K-Means cluster visualization")
    st.caption("StandardScaler prepares the 14 numerical features. K-Means creates clusters. PCA projects the scaled data into two dimensions for visualization.")
    left, right = st.columns([1.5, 1])
    with left:
        fig = px.scatter(view, x="PCA_1", y="PCA_2", color=view["Cluster"].astype(str),
                         hover_name="Area", title="PCA projection of neighborhood clusters",
                         labels={"PCA_1":"Principal Component 1","PCA_2":"Principal Component 2","color":"Cluster"})
        st.plotly_chart(fig, use_container_width=True)
    with right:
        counts = view["Cluster"].value_counts().sort_index().rename_axis("Cluster").reset_index(name="Localities")
        fig = px.bar(counts, x="Cluster", y="Localities", title="Localities per cluster")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Average neighborhood profile by cluster")
    st.dataframe(view.groupby("Cluster")[FEATURES].mean().round(1), use_container_width=True)
    st.info("PCA is for visualization; K-Means runs on all 14 standardized features. Silhouette score is not accuracy.")

with map_tab:
    st.subheader("Explore neighborhoods across Pune")
    mapped = view.dropna(subset=["Latitude", "Longitude"])
    if mapped.empty:
        st.warning("No valid coordinates in the selected localities.")
    else:
        fmap = folium.Map(location=[mapped["Latitude"].mean(), mapped["Longitude"].mean()],
                          zoom_start=11, tiles="OpenStreetMap", control_scale=True)
        Fullscreen(position="topright").add_to(fmap)
        palette = ["#1769aa", "#e76f51", "#2a9d8f", "#9b5de5", "#f4a261", "#6c757d"]
        for _, row in mapped.iterrows():
            color = palette[int(row["Cluster"]) % len(palette)]
            popup = (f"<b>{row['Area']}</b><br>Cluster: {row['Cluster']}<br>"
                     f"Average PG rent: ₹{row['Avg_PG_Rent']:,.0f}<br>"
                     f"PG availability: {int(row['PG_Count'])}<br>Colleges: {int(row['College_Count'])}")
            folium.CircleMarker([row["Latitude"], row["Longitude"]], radius=7, color=color,
                                fill=True, fill_color=color, fill_opacity=.85,
                                tooltip=str(row["Area"]),
                                popup=folium.Popup(popup, max_width=280)).add_to(fmap)
        st_folium(fmap, use_container_width=True, height=620, returned_objects=[], key="pune_map")

with data_tab:
    st.subheader("Locality-level records")
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Download filtered data (CSV)", view.to_csv(index=False).encode("utf-8"),
                       "pune_student_neighborhoods_filtered.csv", "text/csv")

with st.expander("Methodology and data limitations"):
    st.markdown("""
    - **Input:** 14 numerical locality features covering PGs, rent, colleges, food, amenities, healthcare and transport.
    - **Preprocessing:** StandardScaler makes differently scaled features comparable.
    - **Clustering:** K-Means groups neighborhoods with similar feature profiles.
    - **Evaluation:** Silhouette score is a clustering diagnostic, not predictive accuracy.
    - **Visualization:** PCA reduces the feature space to two components for plotting only.
    - **Geography:** Latitude and longitude are used for mapping, not as K-Means input features.
    - **Data quality:** Validate estimated PG rents and amenity counts against current local sources before real housing decisions.
    """)

st.markdown("---")
st.markdown('<div class="footer">StudentHub · Pune Student Neighborhood Clustering · Python + Scikit-learn + Streamlit</div>', unsafe_allow_html=True)
