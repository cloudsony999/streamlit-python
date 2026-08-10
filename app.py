import streamlit as st
from config import supply_con as sc

st.header('PYTHON MYSQL APPLICATION')

query=st.text_input('enter query...')

sb=st.button('click for SQL execution')

if sb:
    conn=sc()
    # st.write(f"I got a connection {conn}.")
    cur=conn.cursor()
    cur.execute(query)
    rows=cur.fetchall()
    for _ in rows:
        st.write(_)


    





