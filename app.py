import streamlit as st
from streamlit_option_menu import option_menu
from services.service_task_add import service_add_task

tab = option_menu(None, ["ADD", "List"], icons=["check2-square", "archive"] , orientation="horizontal")

if tab == "ADD":
    st.write("Add your Task")
    with st.form("Add your Task"):
        tittle = st.text_input("Tittle")
        details = st.text_input("Details")
        final_data = st.date_input("Final data")
        time = st.time_input("Time")
        btn = st.form_submit_button("Add", use_container_width=True)

    if btn:
        try:
            complete = service_add_task(tittle, details, final_data, time)
            if complete == 1:
                st.success(f"Details added ({complete})")
            else:
                st.error("Error: fill in all fields")
        except Exception as e:
            st.error(f"Error : {e}")
