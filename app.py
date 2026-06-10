import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

#schema = pd.read_csv(r'C:\Users\User\Dropbox\Streamlit\Test2\schema.txt', index_col="Column")
#df = pd.read_csv(r'C:\Users\User\Dropbox\Streamlit\Test2\results.txt', index_col="Respondent")
df = pd.read_csv('results.txt', index_col="Respondent")

options = ['Yes','No']
choice = st.selectbox('Choose an option:', options)

filt = df['Hobbyist'] == choice
df2 = df[filt]
country_grp = df2.groupby('Country')
df2 = country_grp['Country'].value_counts()


fig, ax = plt.subplots()
df2.plot(kind='bar', x='Country', y='count', ax=ax)
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

st.pyplot(fig)

