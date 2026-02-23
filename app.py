import streamlit as st
import pickle
import pandas as pd

st.set_page_config(page_title="IPL Win Predictor", layout="centered")
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 18px;
    }
    .result-box {
        padding: 20px;
        border-radius: 15px;
        background-color: #1c1f26;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

teams = ['Sunrisers Hyderabad',
 'Mumbai Indians',
 'Royal Challengers Bangalore',
 'Kolkata Knight Riders',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Rajasthan Royals',
 'Delhi Capitals']

cities = ['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
       'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
       'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
       'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
       'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
       'Sharjah', 'Mohali', 'Bengaluru']

pipe = pickle.load(open('pipe.pkl','rb'))

st.title("IPL Match Win Predictor")
st.markdown("### Real-time Match Win Probability Prediction")

st.divider()

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox('Select the batting team', sorted(teams))

with col2:
    bowling_team = st.selectbox('Select the bowling team', sorted(teams))

selected_city = st.selectbox('Select host city', sorted(cities))

st.divider()

# Match Situation
st.subheader("Match Situation")

target = st.number_input('Target', min_value=1)

col3, col4, col5 = st.columns(3)

with col3:
    score = st.number_input('Current Score', min_value=0)

with col4:
    overs = st.number_input('Overs Completed', 
                            min_value=0.0, 
                            max_value=20.0, 
                            step=0.1, 
                            format="%.1f")

with col5:
    wickets = st.number_input('Wickets Out', 0, 10)

st.divider()

# Prediction 
if st.button('Predict Probability'):

    runs_left = target - score
    balls_left = 120 - (overs*6)
    wickets = 10 - wickets
    crr = score/overs if overs > 0 else 0
    rrr = (runs_left*6)/balls_left if balls_left > 0 else 0

    input_df = pd.DataFrame({
        'batting_team':[batting_team],
        'bowling_team':[bowling_team],
        'city':[selected_city],
        'runs_left':[runs_left],
        'balls_left':[balls_left],
        'wickets':[wickets],
        'total_runs_x':[target],
        'crr':[crr],
        'rrr':[rrr]
    })

    result = pipe.predict_proba(input_df)
    loss = result[0][0]
    win = result[0][1]

    st.subheader("Match Win Probability")

    col6, col7 = st.columns(2)

    with col6:
        st.markdown(f"<div class='result-box'><h2>{batting_team}</h2><h1>{round(win*100)}%</h1></div>", unsafe_allow_html=True)
        st.progress(float(win))

    with col7:
        st.markdown(f"<div class='result-box'><h2>{bowling_team}</h2><h1>{round(loss*100)}%</h1></div>", unsafe_allow_html=True)
        st.progress(float(loss))