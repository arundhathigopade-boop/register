import streamlit as st
import sqlite3
import pandas as pd
####################################
#st.title("REGISTRATION FORM!!!!!!!!!!!")
conn=sqlite3.connect("usr.db",check_same_thread=False)
cursor= conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS user(name text,pwd integer)""")
conn.commit()
#menu=["INSERT"]
choice=st.sidebar.selectbox("MENU",["LOGIN","REGISTER"])
if choice=="REGISTER":
    st.title("REGISTRATION FORM!!!!!!!!!!!")
    #eid=st.number_input("ID")
    name=st.text_input("NAME")
    pwd=st.text_input("password",type="password")
    #phno=st.number_input("phone number")
    if st.button("REGISTER"):
        
        cursor.execute("""INSERT INTO user(name,pwd)VALUES(?,?)""",(name,pwd))
        conn.commit()
        st.balloons()
        #st.success("USERS ADDED SUCCESSFULLY!!!")
if choice=="LOGIN":
    name=st.text_input("USERNAME")
    pwd=st.text_input("PASSWORD",type="password")
    if(st.button("LOGIN")):
        cursor.execute("""SELECT*FROM user WHERE name=? AND pwd=?""",(name,pwd))
        result=cursor.fetchone()
        if result:
            st.success("valid user")
        else:
            st.success("invalid user")
        st.snow()
