
import streamlit as st
import pandas as pd 
import plotly.express as px

df = pd.read_csv('nanofluid_heat_transfer_dataset.csv', encoding='latin-1')
df.columns = df.columns.str.strip()
df = df.dropna()
df = df.drop_duplicates()

def get_results(temp, velocity, vol_frac, particle):
    filtered = df[
          (df["Temperature (°C)"].between(temp-5, temp+5)) &
          (df["Flow_Velocity (m/s)"].between(velocity-1, velocity+1)) &
          (df["Volume(%)"].between(vol_frac-0.01, vol_frac+0.01)) &
          (df["Nanoparticle_Type"] == particle)
    ]
    return filtered

st.title("Nanofluid Heat Transfer Dataset")

temp = st.sidebar.slider("Temperature (°C)", min_value=float(df["Temperature (°C)"].min()), max_value=float(df["Temperature (°C)"].max()), step=0.1)
velocity = st.sidebar.slider("Flow Velocity (m/s)", min_value=float(df["Flow_Velocity (m/s)"].min()), max_value=float(df["Flow_Velocity (m/s)"].max()), step=0.1)
vol_frac = st.sidebar.slider("Volume (%)", min_value=float(df["Volume(%)"].min()), max_value=float(df["Volume(%)"].max()), step=0.01)
particle = st.sidebar.selectbox("Nanoparticle Type", df["Nanoparticle_Type"].unique())

fig = px.scatter(df, x="Temperature (°C)", y="Coefficient (W/mÂ²K)", color="Nanoparticle_Type")
st.plotly_chart(fig)

grouped = df.groupby("Nanoparticle_Type")["Coefficient (W/mÂ²K)"].mean()
st.bar_chart(grouped)

filtered = get_results(temp, velocity, vol_frac, particle)

st.subheader("Filtered Results")
st.write(f"**{len(filtered)} rows found**")
st.markdown("### Insight")
st.write(
    "This dashboard allows exploration of how nanofluid parameters affect heat transfer performance. "
    "Users can identify optimal configurations for improved thermal efficiency."
)

if not filtered.empty:
    st.dataframe(filtered, use_container_width=True)
    best = filtered.sort_values("Coefficient (W/mÂ²K)", ascending=False).iloc[0]
    st.subheader("Best Configuration")
    st.write(best)
else:
    st.warning("No matching data found. Try adjusting the filters.")


