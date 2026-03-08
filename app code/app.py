import streamlit as st
import pickle
import numpy as np
import pandas as pd
st.header('Flood Prediction')

with open('flood_label_encoder.pkl','rb') as file:
    label = pickle.load(file)
    

with open('flood_model.pkl','rb') as file:
    model = pickle.load(file)
    
with open('flood_scaling.pkl','rb') as file:
    scale = pickle.load(file)
test = []   
Latitude = st.number_input('Enter Latitude : ',min_value=0.0,placeholder='Type Latitude...')
test.append(Latitude)
Longitude = st.number_input('Enter Longitude : ',min_value=0.0,placeholder='Type Longitude...')
test.append(Longitude)
Rainfall = st.number_input('Enter Rainfall (mm) : ',min_value=0.0,placeholder='Type Rainfall (mm)...')
test.append(Rainfall)
Temperature= st.number_input('Enter Temperature (°C) : ',min_value=0.0,placeholder='Type Temperature (°C)...')
test.append(Temperature)
Humidity= st.number_input('Enter Humidity (%) : ',min_value=0.0,placeholder='Type Humidity (%)...')
test.append(Humidity)
River_Discharge= st.number_input('Enter River Discharge (m³/s) : ',min_value=0.0,placeholder='Type River Discharge (m³/s)...')
test.append(River_Discharge)
Water_Level= st.number_input('Enter Water Level (m) : ',min_value=0.0,placeholder='Type Water Level (m)...')
test.append(Water_Level)
Elevation= st.number_input('Enter Elevation (m) : ',min_value=0.0,placeholder='Type Elevation (m)...')
test.append(Elevation)
Land_Cover = st.selectbox('Choice land cover : ',['Water Body', 'Forest', 'Agricultural', 'Desert', 'Urban'])
test.append(Land_Cover)
Soil_Type = st.selectbox('Select soil type : ',['Clay', 'Peat', 'Loam', 'Sandy', 'Silt']) 
test.append(Soil_Type)
Population_Density = st.number_input('Enter Population Density : ',min_value=0.0,placeholder='Type Population Density...')
test.append(Population_Density)
Infrastructure = st.selectbox('Enter Infrastructure (0 for no infrastructure, 1 for presence of infrastructure): ',[0,1])
test.append(Infrastructure)
Historical_Floods = st.selectbox('Enter Historical Floods (0 for no history, 1 for history of floods) : ',[0,1]) 
test.append(Historical_Floods)

columns = ['Latitude','Longitude','Rainfall (mm)','Temperature (°C)','Humidity (%)','River Discharge (m³/s)','Water Level (m)','Elevation (m)','Land Cover','Soil Type','Population Density','Infrastructure','Historical Floods']

df = pd.DataFrame([test],columns=columns)


label_col=['Land Cover','Soil Type']

for c in label_col:
    le = label[c]
    df[c] = le.transform(df[c])
    
num_col = ['Latitude','Longitude','Rainfall (mm)','Temperature (°C)','Humidity (%)','River Discharge (m³/s)','Water Level (m)','Elevation (m)','Population Density']
df[num_col] = scale.transform(df[num_col])

prediction = model.predict(df)
if st.button('Flood Predict'):
    if prediction==0:
        st.success('No Flood')
    elif prediction==1:
        st.warning('Flood')
