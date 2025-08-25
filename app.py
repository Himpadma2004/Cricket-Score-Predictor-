import streamlit as st
import pickle
import os
import pandas as pd

# Load the trained pipeline
pipe = pickle.load(open('pipe.pkl', 'rb'))

# Team and city options
teams = [
    'Australia', 'India', 'Bangladesh', 'New Zealand', 'South Africa',
    'England', 'West Indies', 'Afghanistan', 'Pakistan', 'Sri Lanka'
]

team_logo = {
    'Australia': 'logos/aus.png',
    'India': 'logos/ind.png',
    'Bangladesh': 'logos/ban.png',
    'New Zealand': 'logos/nz.png',
    'South Africa': 'logos/as.png',
    'England': 'logos/eng.png',
    'West Indies': 'logos/wi.png',
    'Afghanistan': 'logos/af.png',
    'Pakistan': 'logos/pak.png',
    'Sri Lanka': 'logos/sl.png'
}

cities = [
    'Colombo', 'Mirpur', 'Johannesburg', 'Dubai', 'Auckland', 'Cape Town',
    'London', 'Pallekele', 'Barbados', 'Sydney', 'Melbourne', 'Durban',
    'St Lucia', 'Wellington', 'Lauderhill', 'Hamilton', 'Centurion',
    'Manchester', 'Abu Dhabi', 'Mumbai', 'Nottingham', 'Southampton',
    'Mount Maunganui', 'Chittagong', 'Kolkata', 'Lahore', 'Delhi', 'Nagpur',
    'Chandigarh', 'Adelaide', 'Bangalore', 'St Kitts', 'Cardiff',
    'Christchurch', 'Trinidad'
]

# App header with logo
colLogo, colTitle = st.columns([1, 4])
with colLogo:
    if os.path.exists('logos/t20.png'):
        st.image('logos/t20.png', width=80)
with colTitle:
    st.title("Cricket Run Predictor")
    st.text("by Himpadma Patel")

# Team selection
col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox("Batting Team:", sorted(teams))
with col2:
    bowling_team = st.selectbox("Bowling Team:", sorted(teams))

# City selection
select_city = st.selectbox("Select the Host City:", sorted(cities))

# Match details input
col3, col4, col5 = st.columns(3)
with col3:
    score = st.number_input("Enter the Current Score:", min_value=0, step=1)
with col4:
    over = st.number_input("Enter Overs Done (works for over > 5):", min_value=0.0, max_value=20.0, step=0.1)
with col5:
    wickets = st.number_input("Enter the Number of Wickets Out:", min_value=0, max_value=10, step=1)

last_5_over_run = st.number_input("Enter the Runs of Last 5 Overs:", min_value=0, step=1)

# Prediction
if st.button("Predict Score"):
    if over > 0:
        balls_left = 120 - (over * 6)
        wickets_left = 10 - wickets
        crr = score / over

        input_df = pd.DataFrame({
            'batting_team': [batting_team],
            'bowling_team': [bowling_team],
            'city': [select_city],
            'current_score': [score],
            'ball_left': [balls_left],
            'wicket_left': [wickets_left],
            'crr': [crr],
            'last_five': [last_5_over_run]
        })

        # Make prediction
        result = pipe.predict(input_df)

        # Display results
        colA, colB = st.columns([2, 5])
        with colA:
            st.image(team_logo[batting_team], width=150, caption=batting_team)
        with colB:
            st.header(f"Predicted Score of {batting_team} was {int(result[0])}")

        colC, colD = st.columns([3, 1])
        with colC:
            st.header(f"Against {bowling_team}")
        with colD:
            st.image(team_logo[bowling_team], width=150, caption=bowling_team)
    else:
        st.error("Overs must be greater than 0 to calculate prediction.")
