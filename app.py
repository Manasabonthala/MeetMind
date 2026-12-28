
import streamlit as st
import pandas as pd
from meetmind import process_meeting_notes

# Page configuration
st.set_page_config(
    page_title="MeetMind",
    page_icon="🧠",
    layout="wide"
)

# App title
st.title("🧠 MeetMind")
st.subheader("AI Meeting Intelligence & Action Tracker")

st.write(
    "Convert meeting notes into structured action items "
    "with owners, deadlines, and priorities."
)

st.divider()

st.header("📝 Enter Meeting Notes")

meeting_notes = st.text_area(
    "Paste your meeting notes or transcript here:",
    placeholder="Example: John will complete the dashboard by Friday. Sarah will review the data.",
    height=200
)

st.divider()

if st.button("✨ Extract Action Items", type="primary"):

    if not meeting_notes.strip():
        st.warning("Please enter meeting notes first.")

    else:
        with st.spinner("MeetMind is analysing your meeting notes..."):
            try:
                result = process_meeting_notes(meeting_notes)

                st.success("Action items extracted successfully!")

                # Convert action items into a DataFrame
                df = pd.DataFrame(result["actions"])

                # Dashboard summary
                st.subheader("📊 Action Items Overview")

                total_tasks = len(df)
                high_tasks = (df["priority"] == "High").sum()
                medium_tasks = (df["priority"] == "Medium").sum()
                low_tasks = (df["priority"] == "Low").sum()

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("Total Tasks", total_tasks)
                col2.metric("🔴 High Priority", high_tasks)
                col3.metric("🟡 Medium Priority", medium_tasks)
                col4.metric("🟢 Low Priority", low_tasks)

                st.divider()

                st.subheader("📋 Extracted Action Items")

                # Highlight priority values
                def highlight_priority(value):
                    if value == "High":
                        return (
                            "background-color: #ffcccc; "
                            "color: #990000; font-weight: bold"
                        )
                    elif value == "Medium":
                        return (
                            "background-color: #fff2cc; "
                            "color: #996600; font-weight: bold"
                        )
                    elif value == "Low":
                        return (
                            "background-color: #d9ead3; "
                            "color: #274e13; font-weight: bold"
                        )
                    return ""

                styled_df = df.style.map(
                    highlight_priority,
                    subset=["priority"]
                )

                # Display action items
                st.dataframe(
                    styled_df,
                    use_container_width=True,
                    hide_index=True
                )

                # Convert action items into CSV
                csv = df.to_csv(index=False).encode("utf-8")

                # Download CSV button
                st.download_button(
                    label="📥 Download Action Items (CSV)",
                    data=csv,
                    file_name="meetmind_action_items.csv",
                    mime="text/csv"
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
