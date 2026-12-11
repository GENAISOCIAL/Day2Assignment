import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade Manager", page_icon="🎓", layout="wide")
st.title("🎓 Student Grade Manager")
st.write("Add students, see grades, class stats, chart and download report.")

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    elif mark >= 50:
        return "E"
    else:
        return "F"

def get_grade_color(grade):
    colors = {"A": "🟢", "B": "🔵", "C": "🟡", "D": "🟠", "E": "🟣", "F": "🔴"}
    return colors.get(grade, "")

if "students" not in st.session_state:
    st.session_state.students = []

with st.sidebar:
    st.header("➕ Add Student")
    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Name", placeholder="e.g. Divya")
        mark = st.number_input("Mark", min_value=0, max_value=100, step=1, value=0)
        submitted = st.form_submit_button("Add Student", use_container_width=True)
        if submitted:
            if not name.strip():
                st.error("Please enter a name.")
            elif mark < 0 or mark > 100:
                st.error("Mark must be between 0 and 100.")
            else:
                grade = get_grade(int(mark))
                st.session_state.students.append({
                    "Name": name.strip().title(),
                    "Mark": int(mark),
                    "Grade": grade
                })
                st.success(f"Added {name} - {mark} - Grade {grade}")

    st.divider()
    st.header("🔍 Filter & Search")
    search = st.text_input("Search by name", placeholder="Type name...")
    grade_filter = st.multiselect(
        "Filter by Grade",
        options=["A", "B", "C", "D", "E", "F"],
        default=["A", "B", "C", "D", "E", "F"]
    )
    st.divider()
    if st.button("🗑️ Clear All Students", use_container_width=True):
        st.session_state.students = []
        st.rerun()

if st.session_state.students:
    filtered = st.session_state.students
    if search:
        filtered = [s for s in filtered if search.lower() in s["Name"].lower()]
    if grade_filter:
        filtered = [s for s in filtered if s["Grade"] in grade_filter]

    df = pd.DataFrame(filtered) if filtered else pd.DataFrame(columns=["Name", "Mark", "Grade"])
    marks = [s["Mark"] for s in st.session_state.students]
    avg = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    total = len(marks)
    passed = len([m for m in marks if m >= 50])

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("👥 Total Students", total)
    col2.metric("📊 Average", f"{avg:.1f}")
    col3.metric("🏆 Highest", highest)
    col4.metric("📉 Lowest", lowest)
    col5.metric("✅ Passed (50+)", f"{passed}/{total}")

    st.divider()
    left, right = st.columns([1.2, 1])

    with left:
        st.subheader(f"📋 All Students ({len(filtered)} shown)")
        if not filtered:
            st.warning("No students match your filter.")
        else:
            display_df = df.copy()
            display_df[""] = display_df["Grade"].apply(get_grade_color)
            display_df = display_df[["", "Name", "Mark", "Grade"]]
            st.dataframe(display_df, use_container_width=True, hide_index=True)

            # --- DELETE WITH --Select-- DEFAULT ---
            st.subheader("❌ Delete Student")
            names = ["--Select--"] + [f"{s['Name']} - {s['Mark']} ({s['Grade']})" for s in st.session_state.students]
            to_delete = st.selectbox("Select student to delete", options=names, index=0)
            if st.button("Delete Selected"):
                if to_delete == "--Select--":
                    st.warning("Please select a student to delete.")
                else:
                    idx = names.index(to_delete) - 1
                    removed = st.session_state.students.pop(idx)
                    st.success(f"Deleted {removed['Name']}")
                    st.rerun()

    with right:
        st.subheader("📊 Marks Bar Chart")
        if filtered:
            chart_df = pd.DataFrame(filtered).set_index("Name")["Mark"]
            st.bar_chart(chart_df, color="#4CAF50")
            st.subheader("🥧 Grade Distribution")
            grade_counts = pd.DataFrame(filtered)["Grade"].value_counts().sort_index()
            st.bar_chart(grade_counts)

    st.divider()
    st.subheader("📥 Download Report")
    csv = pd.DataFrame(st.session_state.students).to_csv(index=False).encode('utf-8')
    st.download_button(label="Download CSV", data=csv, file_name="student_grades.csv", mime="text/csv", use_container_width=True)

else:
    st.info("👈 No students yet. Add one from the sidebar to see table, metrics and chart.")

st.divider()
st.caption("Grading Scale: 90+ = A | 80-89 = B | 70-79 = C | 60-69 = D | 50-59 = E | Below 50 = F")