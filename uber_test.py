import streamlit as st
import pandas as pd
import numpy as np

st.title('Uber Pickups in New York City')

DATA_URL = ('https://s3-us-west-2.amazonaws.com/'
            'streamlit-demo-data/uber-raw-data-sep14.csv.gz')

#raw datafile, have datetime but when it is loaded in, it change to string
#create a function to clean the data to use the correct data type
#the function will include record limitator to show because the dataset is too large

DATE_COLUMN = 'date/time'

#slider is changing, everything is changing which is a bit slow because it is caching all the data into the computer while it is running so go back before the load and add a cache data
#caching data, so it won't pull from the source again and the loading will be faster
@st.cache_data

def load_data(nrows):
    data = pd.read_csv(DATA_URL, nrows = nrows)
    lowercase = lambda x:str(x).lower() #values within the column lowercase
    data.rename(lowercase, axis = 'columns', inplace = True) #change columns to lowercase
    data[DATE_COLUMN] = pd.to_datetime(data[DATE_COLUMN]) #change the data back to date/time data type
    return data #return data after it has been clean
    
data_load_state = st.text('Loading Data...') #print this out to show that the data is loading
data = load_data(10000) #how many records to load
data_load_state.text('Loading Data...Done!') #say that it is done

#checkbox to hide the raw table when it is not needed
if st.checkbox('Show Raw Data'):
        st.subheader('Raw Data')
        st.write(data) #write out the information as needed, so this will create a table

#draw a histogram to show how many pickups they are in the day, 24 hours in a day so 24 bin
#has to be 00:00 to 23:59

st.subheader('Number of Pickups per Hour')

#use numpy to aggregate the rows between each hour set

hist_values = np.histogram(
    data[DATE_COLUMN].dt.hour, #call the hour in the date/time
    bins = 24, 
    range = (0,24))[0]  #range is start at 0 and stop before 24, no space in between the range and [0]

#plot a bar chart
st.bar_chart(hist_values) 

#???? extracting the hour from the dataset to make the slider for selecting
#takes from dt.hour of all the hour and range of values. It starts at 0 to 23 and start at 17. This change from 0 to 23 and gets stored into hour_to_filter
hour_to_filter = st.slider('hour', 0, 23, 17) 

#extract all of the column that has that hour in them
#whenever the slider is equal to the hour_to_filter, store it to filtered_data
filtered_data = data[data[DATE_COLUMN].dt.hour == hour_to_filter]

#%s is a string function, calling the whatever the value is based on the hour_to_filter
st.subheader('Map of all pickups at %s:00' %hour_to_filter)

#draw the map
st.map(filtered_data)
