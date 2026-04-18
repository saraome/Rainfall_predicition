# -*- coding: utf-8 -*-


import numpy as np
import pickle
import streamlit as st
import pandas as pd



# loading the saved model

with open("rainfall_prediction_model.pkl", "rb") as file:
    model_data = pickle.load(file)
    model = model_data["model"]
    scaler = model_data["scaler"]
    feature_names = model_data["feature_names"]


# creating a function for Prediction

def Rainfall_prediction(input_data):
    

    # changing the input_data to numpy array
    input_data_as_numpy_array = np.asarray(input_data)
    input_df = pd.DataFrame([input_data_as_numpy_array], columns=feature_names)
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)

    if (prediction[0] == 1):
      return 'Rainfall'
    else:
      return 'No Rainfall'
  
    
  
def main():
    
    
    # giving a title
    st.title('Rainfall Prediction Web App')
    
    
    # getting the input data from the user
    
    
    pressure = st.number_input('pressure')
    maxtemp = st.number_input('maxtemp')
    temparature = st.number_input('temperature')
    mintemp = st.number_input('mintemp')
    dewpoint = st.number_input('dewpoint')
    humidity = st.number_input('humidity')
    cloud = st.number_input('cloud')
    sunshin = st.number_input('sunshine')
    winddirection = st.number_input('winddirection')
    windspeed = st.number_input('windspeed')
    
    
    # code for Prediction
    diagnosis = ''
    
    # creating a button for Prediction
    
    if st.button('Rainfall Test Result'):
        diagnosis = Rainfall_prediction([pressure, maxtemp, temparature, mintemp, dewpoint, humidity, cloud, sunshin, winddirection, windspeed ])
        
        
    st.success(diagnosis)
    
    
    
    
    
if __name__ == '__main__':
    main()
    
    
    
    
    
    
    
    
    
    
    
    
  
    
  