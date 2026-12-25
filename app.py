from datetime import date
import streamlit as st
from database import add_internship, get_internship, update_status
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
    "ID",
    "Company",
    "Position",
    "Location",
    "Stage of Application",
    "Application Date",
    "Description"
])

df = df.set_index("ID")
df.insert(0, "", range(1, len(df) + 1))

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



save_changes = st.button("Save Changes")

if save_changes == True:
    df_soa = df["Stage of Application"]
    edited_df_soa = edited_df["Stage of Application"]
    changes = df_soa != edited_df_soa #where they are different
    filtered_df = edited_df[changes]
    for index, row in filtered_df.iterrows():
        update_status(index, row["Stage of Application"])
    st.success("Changes saved!")




