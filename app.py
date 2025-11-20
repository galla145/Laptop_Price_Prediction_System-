import streamlit as st
import pickle
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Load pre-trained model and data
xgb = pickle.load(open('xgb_model.pkl', 'rb'))
df = pickle.load(open('data.pkl', 'rb'))

# Assuming you have previously saved encoders and scalers
encoder = pickle.load(open('encoder.pkl', 'rb'))  # Load pre-fitted OneHotEncoder
scaler = pickle.load(open('scaler.pkl', 'rb'))  # Load pre-fitted StandardScaler

st.title("Laptop Predictor")

# User inputs
company = st.selectbox('Brand', df['brand'].unique())
Type = st.selectbox('Type', df['model'].unique())
ram = st.selectbox('RAM(in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64, 128])
screen_size = st.slider('Scrensize in inches', 10.0, 18.0, 13.0)
colour = st.selectbox('Colour', df['color'].unique())
cpu = st.selectbox('CPU', df['cpu'].unique())
cpu_speed = st.slider('CPU Speed in GHz', 0.9, 9120.0, 1.1)
hdd = st.slider('HDD in GB', 1.5, 8000.0, 512.0)
gpu = st.selectbox('GPU', df['graphics'].unique())
gpu_coprocessor = st.selectbox('Gpu Co-processor', df['graphics_coprocessor'].unique())
special_features = st.selectbox('Features', df['special_features'].unique())
os = st.selectbox('OS', df['OS'].unique())
rating = st.slider('Rating', 1.0, 5.0, 2.0)

if st.button('Predict Price'):
   query = np.array([company, Type, ram, screen_size, colour, cpu, cpu_speed, hdd, gpu, gpu_coprocessor, special_features, os,
       rating])
   query = query.reshape(1, 13)
   st.title("The predicted price of this configuration is " + str(int(np.exp(xgb.predict(query)[0]))))
   pass




