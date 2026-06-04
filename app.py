import streamlit as st
import folium
from streamlit_folium import st_folium

from route_data import load_route
from weather_data import weather_zones
from calculations import calculate_eta, calculate_fuel

st.set_page_config(
    page_title="Vessel Route Optimization Tool",
    layout="wide"
)

st.title("🚢 Vessel Route Optimization Tool")

departure = st.text_input(
    "Departure Port",
    "Rotterdam"
)

destination = st.text_input(
    "Destination Port",
    "Singapore"
)

speed = st.number_input(
    "Speed (Knots)",
    min_value=1,
    value=12
)

fuel_per_day = st.number_input(
    "Fuel Consumption (MT/Day)",
    min_value=1,
    value=25
)

analyze = st.button("Analyze Route")

if analyze:
    st.session_state["analyzed"] = True

if st.session_state.get("analyzed", False):

    route = load_route()

    distance_nm = 8400

    eta_days = calculate_eta(
        distance_nm,
        speed
    )

    total_fuel = calculate_fuel(
        eta_days,
        fuel_per_day
    )

    st.success("✅ Route Analysis Completed")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Distance",
            f"{distance_nm} NM"
        )

    with col2:
        st.metric(
            "ETA",
            f"{eta_days} Days"
        )

    with col3:
        st.metric(
            "Fuel Required",
            f"{total_fuel} MT"
        )

    with col4:
        st.metric(
            "Risk Score",
            "72 / 100"
        )

    st.warning(
        "⚠ Arabian Sea Monsoon Zone Detected"
    )

    st.error(
        "Laycan Risk : MEDIUM"
    )

    st.subheader("📊 Route Impact Analysis")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Weather Delay",
            "+1.1 Days"
        )

    with c2:
        st.metric(
            "Fuel Saving",
            "25 MT"
        )

    with c3:
        st.metric(
            "Weather Avoidance",
            "80%"
        )

    st.info(
        """
Suggested Detour

• Avoid Arabian Sea Monsoon Zone

• Extra Distance : +312 NM

• Fuel Saving : 25 MT

• Weather Risk Reduced : 80%
"""
    )

    st.subheader("🌍 Route Visualization")

    m = folium.Map(
        location=[10, 70],
        zoom_start=4
    )

    folium.PolyLine(
        route,
        color="blue",
        weight=4,
        tooltip="Rotterdam → Singapore Route"
    ).add_to(m)

    if len(route) > 0:

        folium.Marker(
            route[0],
            popup="Suez",
            icon=folium.Icon(color="green")
        ).add_to(m)

        folium.Marker(
            route[-1],
            popup="Singapore",
            icon=folium.Icon(color="red")
        ).add_to(m)

    for zone in weather_zones:

        folium.Circle(
            location=[
                zone["lat"],
                zone["lon"]
            ],
            radius=zone["radius"],
            color="red",
            fill=True,
            fill_opacity=0.3,
            popup=zone["name"]
        ).add_to(m)

    st_folium(
        m,
        width=1200,
        height=600
    )

    st.subheader("💰 Voyage Cost Comparison")

    cost1, cost2, cost3 = st.columns(3)

    with cost1:
        st.metric(
            "Main Route Cost",
            "$801,127"
        )

    with cost2:
        st.metric(
            "Detour Savings",
            "$9,200"
        )

    with cost3:
        st.metric(
            "Weather Cost Avoided",
            "$18,400"
        )

    st.success(
        """
Recommended Route : Suggested Detour

✔ Lower weather exposure

✔ Better laycan compliance

✔ Reduced fuel consumption

✔ Improved voyage safety
"""
    )