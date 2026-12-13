import os
import re
import streamlit as st
import pandas as pd
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style("whitegrid")

DATASET_PATH = "rdd2022_india/train"

st.set_page_config(page_title="Road Quality Analysis", layout="wide")
st.title("Road Quality Index & Traffic Congestion Analysis")
st.markdown("Using **RDD2022 Road Damage Dataset** and **Image Annotation Analysis**")

st.info(
"This dashboard analyzes road damage annotations from the RDD2022 dataset. "
"The damaged surface area is calculated from bounding box coordinates, "
"and a Road Quality Index (RQI) is derived to estimate road condition and "
"potential traffic congestion risk."
)


def calculate_rqi(file_path):

    tree = ET.parse(file_path)
    root = tree.getroot()

    width = int(root.find("size/width").text)
    height = int(root.find("size/height").text)

    total_area = width * height

    #if total_area == 0:
    #    return 100, 0
    
    if total_area == 0:
        return None, None  # mark corrupt file

    damage_area = 0

    for obj in root.findall("object"):

        xmin = int(obj.find("bndbox/xmin").text)
        ymin = int(obj.find("bndbox/ymin").text)
        xmax = int(obj.find("bndbox/xmax").text)
        ymax = int(obj.find("bndbox/ymax").text)

        box_area = abs(xmax - xmin) * abs(ymax - ymin)

        damage_area += box_area

    damage_percent = damage_area / total_area
    rqi = 100 - (damage_percent * 100)

    return round(rqi,2), round(damage_percent*100,2)

def classify_road(rqi):

    if rqi >= 95:
        return "Excellent 🟢"
    elif rqi >= 75:
        return "Good 🟡"
    elif rqi >= 45:
        return "Poor 🟠"
    else:
        return "Critical 🔴"


results = []

for file in os.listdir(DATASET_PATH):
    if file.endswith(".xml"):
        path = os.path.join(DATASET_PATH, file)
        rqi, damage = calculate_rqi(path)

        if rqi is not None:  # only add valid files
            results.append({
                "Image": file,
                "RQI": rqi,
                "Damage %": damage
            })


df = pd.DataFrame(results)

BASE_SPEED = 60  # assumed average speed on good roads
df["Estimated Speed (km/h)"] = BASE_SPEED * (df["RQI"] / 100)
avg_speed = round(df["Estimated Speed (km/h)"].mean(), 2)

df["Condition"] = df["RQI"].apply(classify_road)


# Category Charts
st.subheader("Road Condition Categories")
condition_counts = df["Condition"].value_counts()
st.bar_chart(condition_counts)



df["Congestion Risk"] = df["Damage %"].apply(
    lambda x: "High 🔴" if x > 15 else
              "Medium 🟠" if x > 5 else
              "Low 🟢"
)

st.subheader("Estimated Traffic Congestion Risk")
risk_counts = df["Congestion Risk"].value_counts()
st.bar_chart(risk_counts)

# ----- METRICS -----

col1, col2, col3, col4, col5 = st.columns(5)


col1.metric("Average RQI", round(df["RQI"].mean(),2))
col2.metric("Best Road RQI", round(df["RQI"].max(), 2))
col3.metric("Worst Road RQI", round(df["RQI"].min(), 2))
col4.metric("Avg Estimated Speed", f"{avg_speed} km/h")
col5.metric("Total Roads", len(df))


#charts

st.subheader("Data Statistics")

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(4,3))
    sns.heatmap(df[["RQI","Damage %"]].corr(), annot=True, cmap="coolwarm", ax=ax)
    ax.set_title("Correlation Analysis")
    st.pyplot(fig)
    st.write("Correlation between Road Quality Index (RQI) and damage percentage. A clear negative correlation shows that higher damage leads to lower road quality.")
with col2:
    severity = df["Condition"].value_counts()
    fig, ax = plt.subplots(figsize=(4,3))
    ax.pie(severity, labels=severity.index, autopct='%1.1f%%')
    ax.set_title("Damage Severity Breakdown")
    st.pyplot(fig)
    st.write("Distribution of roads by condition category. This gives an overview of how many roads are Excellent, Good, Poor, or Critical.")

col3, col4 = st.columns(2)

with col3:
    fig, ax = plt.subplots(figsize=(4,3))
    sns.histplot(df["RQI"], bins=20, kde=True, ax=ax)
    ax.set_xlabel("Road Quality Index")
    ax.set_ylabel("Number of Roads")
    ax.set_title("RQI Distribution")
    st.pyplot(fig)
    st.write("Frequency distribution of RQI values. It highlights the spread of road quality across the dataset.")

with col4:
    fig, ax = plt.subplots(figsize=(4,3))
    sns.scatterplot(x=df["Damage %"], y=df["RQI"], ax=ax)
    ax.set_xlabel("Damage Percentage")
    ax.set_ylabel("RQI")
    ax.set_title("Damage vs Road Quality")
    st.pyplot(fig)
    st.write("Relationship between damage percentage and RQI. The plot shows that roads with more damage tend to have lower quality.")

col5, col6 = st.columns(2)

with col5:
    fig, ax = plt.subplots(figsize=(4,3))
    sns.countplot(x="Condition", data=df, ax=ax)
    ax.set_title("Road Condition Categories")
    ax.set_xlabel("Condition")
    ax.set_ylabel("Number of Roads")
    st.pyplot(fig)
    st.write("Number of roads in each condition category, helping to identify which condition is most prevalent.")

with col6:
    fig, ax = plt.subplots(figsize=(4,3))
    sns.scatterplot(x=df["RQI"], y=df["Estimated Speed (km/h)"], ax=ax)
    ax.set_title("RQI vs Estimated Traffic Speed")
    ax.set_xlabel("Road Quality Index (RQI)")
    ax.set_ylabel("Estimated Speed (km/h)")
    st.pyplot(fig)
    st.write("Estimated traffic speed plotted against RQI. Higher quality roads allow for higher speeds, linking road condition to potential traffic flow.")
    

# ----- WORST ROADS -----

st.subheader("Top 10 Worst Roads")
st.dataframe(df.sort_values("RQI").head(10))


# ----- FULL DATA -----

st.subheader("Complete Road Analysis")
st.dataframe(
    df.style.background_gradient(subset=["RQI"], cmap="RdYlGn")
)
#st.dataframe(df.sort_values("RQI"))