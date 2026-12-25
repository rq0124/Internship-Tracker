from datetime import date
import streamlit as st
from database import add_internship, get_internship
import pandas as pd

st.title("Internship Tracker")
st.subheader("Add an Internship")

company = st.text_input("Company Name")
position = st.text_input("Position")
location = st.text_input("Location")

statuses = ["Apply Later", "Applied", "Interviewed", "Offer", "Rejected"]

status = st.selectbox("Status", statuses)

date_applied = st.date_input("Date Applied", value=date.today(), format="MM/DD/YYYY")

description = st.text_input("Description/Note", placeholder="goated job :3")

add_job = st.button("Add to List")


if add_job == True:
    if not company.strip() or not position.strip():
        st.error("Please enter a company and position.")
    else:
        add_internship(company, position, location, status, date_applied.isoformat(), description)
        st.success("Internship successfully added!")

internship = get_internship()

df = pd.DataFrame(internship, columns=[
    "",
    "Company",
    "Position",
    "Location",
    "Stage of Application",
    "Application Date",
    "Description"
])

# edited_df = st.data_editor(df, hide_index=True)

edited_df = st.data_editor(
                        df,
                        hide_index=True,
                        column_config={
                            "Stage of Application": st.column_config.SelectboxColumn(
                                options=statuses,
                                required=True #need to pick an option from dropdown to add to db
                            )
                        },
                        disabled=[ #can't edit these
                            "Company",
                            "Position",
                            "Location",
                            "Application Date",
                            "Description"
                        ]
                    )





