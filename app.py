from datetime import date
import streamlit as st
from database import add_internship, get_internship, update_status, delete_internship
import pandas as pd

st.title("Internship Tracker")
st.subheader("Add an Internship")

statuses = ["Apply Later", "Applied", "Interviewed", "Offer", "Rejected"]

if "add_msg" in st.session_state:
    st.success(st.session_state["add_msg"])
    del st.session_state["add_msg"]
    for key in ("company", "position", "location", "description"):
        st.session_state[key] = ""
    st.session_state["statuses"] = statuses[0]
    st.session_state["date_applied"] = date.today()

company = st.text_input("Company Name", key="company")
position = st.text_input("Position", key="position")
location = st.text_input("Location", key="location")

status = st.selectbox("Status", statuses, key="statuses")

date_applied = st.date_input("Date Applied", value=date.today(), format="MM/DD/YYYY", key="date_applied")

description = st.text_input("Description/Note", placeholder="goated job :3", key="description")

add_job = st.button("Add to List")

add_msg = "Internship successfully added!"

if add_job == True:
    if not company.strip() or not position.strip():
        st.error("Please enter a company and position.")
    else:
        add_internship(company, position, location, status, date_applied.isoformat(), description)
        st.session_state["add_msg"] = add_msg
        st.rerun()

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
                        disabled=[ #can't edit these"
                            "",
                            "Company",
                            "Position",
                            "Location",
                            "Application Date",
                            "Description"
                        ]
                    )


save_changes_button = st.button("Save Changes")

if save_changes_button == True:
    df_soa = df["Stage of Application"]
    edited_df_soa = edited_df["Stage of Application"]
    changes = df_soa != edited_df_soa #where they are different
    filtered_df = edited_df[changes]
    if not filtered_df.empty:
        for index, row in filtered_df.iterrows():
            update_status(index, row["Stage of Application"])
        st.success("Changes saved!")
    else:
        st.info("No changes made yet.")

st.subheader("Delete an Internship:")
st.markdown("##### Select Internship")

def display_internships(internship_id):
    company = df.loc[internship_id, "Company"]
    position = df.loc[internship_id, "Position"]
    return f"{company} - {position}"

selected_deletion = st.selectbox("", df.index, format_func=display_internships)

delete_internship_button = st.button("Delete Internship")

del_msg = "Internship successfully deleted!"

if "del_msg" in st.session_state: 
    st.info(st.session_state["del_msg"])
    del st.session_state["del_msg"]
    st.session_state["confirm_delete"] = False

confirmation = st.checkbox("Confirm deletion?", key="confirm_delete")

if delete_internship_button:
    if confirmation:
        delete_internship(selected_deletion)
        st.session_state["del_msg"] = del_msg
        st.rerun()
    else:
        st.warning("Error: Confirmation needed.")



