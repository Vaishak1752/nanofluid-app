import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('nanofluid_heat_transfer_dataset.csv', encoding='latin-1')
df.columns = df.columns.str.strip()
df = df.dropna()
df = df.drop_duplicates()

st.title("Nanofluid Heat Transfer Dashboard")

# Build a consistent color map for all nanoparticle types
all_particles = df["Nanoparticle_Type"].unique().tolist()
color_map = {
    p: px.colors.qualitative.Plotly[i % len(px.colors.qualitative.Plotly)]
    for i, p in enumerate(all_particles)
}

# Sidebar filters
particle = st.sidebar.selectbox("Nanoparticle Type", all_particles)
base_fluid = st.sidebar.selectbox("Base Fluid", df["Base_Fluid"].unique())

# Filter dataframe by both selections
filtered_df = df[
    (df["Nanoparticle_Type"] == particle) &
    (df["Base_Fluid"] == base_fluid)
]

st.subheader(f"Heat Transfer Coefficient — {particle} in {base_fluid}")

# --- Scatter plot ---
if not filtered_df.empty:
    fig = px.scatter(
        filtered_df,
        x="Temperature (°C)",
        y="Coefficient (W/mÂ²K)",
        color="Nanoparticle_Type",
        color_discrete_map=color_map,
        hover_data={col: True for col in filtered_df.columns},
        title=f"{particle} / {base_fluid} — Temperature vs Heat Transfer Coefficient",
        template="plotly_white",
    )
    fig.update_traces(marker=dict(size=9, opacity=0.8))
    fig.update_layout(legend_title_text="Nanoparticle Type", height=480)

    event = st.plotly_chart(fig, use_container_width=True, on_select="rerun", selection_mode="points")

    if event and event.selection and event.selection.get("points"):
        point = event.selection["points"][0]
        point_index = point.get("point_index")
        if point_index is not None:
            row = filtered_df.iloc[point_index]
            st.subheader("📌 Selected Point Details")
            st.dataframe(row.to_frame(name="Value"), use_container_width=True)
    else:
        st.info("👆 Click any point on the chart to see its full details.")
else:
    st.warning(f"No data found for **{particle}** in **{base_fluid}**. Try a different combination.")

# --- Bar chart: avg coefficient per Nanoparticle Type for selected base fluid ---
st.subheader(f"Avg Heat Transfer Coefficient by Nanoparticle Type — {base_fluid}")
bar_data = df[df["Base_Fluid"] == base_fluid] \
    .groupby("Nanoparticle_Type")["Coefficient (W/mÂ²K)"].mean().reset_index()
bar_data.columns = ["Nanoparticle_Type", "Avg Coefficient (W/m²K)"]

bar_fig = px.bar(
    bar_data,
    x="Nanoparticle_Type",
    y="Avg Coefficient (W/m²K)",
    color="Nanoparticle_Type",
    color_discrete_map=color_map,
    template="plotly_white",
    title=f"Average Coefficient per Nanoparticle Type in {base_fluid}",
)
bar_fig.update_layout(showlegend=False)
st.plotly_chart(bar_fig, use_container_width=True)

# --- Data table ---
st.subheader(f"All Data — {particle} / {base_fluid}")
st.write(f"**{len(filtered_df)} rows**")

if not filtered_df.empty:
    st.dataframe(filtered_df, use_container_width=True)

    best = filtered_df.sort_values("Coefficient (W/mÂ²K)", ascending=False).iloc[0]
    st.subheader("🏆 Best Configuration")
    st.dataframe(best.to_frame(name="Value"), use_container_width=True)

st.markdown("### Insight")
st.write(
    "Select a nanoparticle type and base fluid from the sidebar to filter all charts. "
    "Click any scatter point to inspect its full parameter details. "
    "The bar chart shows average thermal performance across all nanoparticle types for the selected base fluid."
)
