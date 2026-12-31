# from html import escape

# import streamlit as st

# from backend import (
#     ATTENDANCE_OPTIONS, SUBJECT, TEACHER_ID, TEACHER_PASSWORD,
#     PerformanceTracker, Teacher,
# )

# st.set_page_config(page_title="Student Management System", page_icon="🎓",
#                    layout="wide")

# CSS = """
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;600&display=swap');
# .stApp { font-family: 'Figtree', sans-serif; }
# h1, h2, h3, .hero b, .stat b, .grade { font-family: 'Bricolage Grotesque', sans-serif !important; }
# .hero { padding: 2.2rem; border-radius: 24px; color: #fff; margin-bottom: 1.2rem;
#   background: linear-gradient(120deg, #1e2a78, #5b3fd6, #0f8b8d, #1e2a78);
#   background-size: 300% 300%; animation: flow 12s ease infinite; }
# .hero b { display: block; font-size: clamp(1.7rem, 4vw, 3rem); line-height: 1.1; }
# .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 1rem; }
# .stat, .card { border: 1px solid rgba(128,128,128,.25); border-radius: 18px;
#   padding: 1.2rem; background: rgba(128,128,128,.07); }
# .stat b { display: block; font-size: 2.1rem; }
# .stat { transition: transform .2s; } .stat:hover { transform: translateY(-4px); }
# .card { max-width: 640px; margin: 1rem auto; animation: rise .5s ease; }
# .top { display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
# .grade { font-size: 2.6rem; font-weight: 800; width: 84px; height: 84px; flex: none;
#   border-radius: 50%; border: 5px double currentColor; display: grid;
#   place-items: center; animation: stamp .6s .3s both; }
# .row { display: flex; justify-content: space-between; margin-top: 1.1rem; }
# .bar { height: 10px; border-radius: 9px; background: rgba(128,128,128,.2); overflow: hidden; }
# .bar i { display: block; height: 100%; border-radius: 9px;
#   background: linear-gradient(90deg, #5b3fd6, #14b8a6); animation: fill 1.2s ease; }
# .warn { margin-top: 1rem; padding: .6rem 1rem; border-radius: 10px;
#   background: rgba(245,158,11,.18); }
# .stButton button, .stFormSubmitButton button { border-radius: 12px; transition: transform .15s; }
# .stButton button:hover, .stFormSubmitButton button:hover { transform: translateY(-2px); }
# @keyframes flow { 50% { background-position: 100% 50%; } }
# @keyframes rise { from { opacity: 0; transform: translateY(16px); } }
# @keyframes stamp { from { opacity: 0; transform: scale(2) rotate(-25deg); } }
# @keyframes fill { from { width: 0; } }
# @media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
# </style>
# """


# @st.cache_resource
# def get_data():
#     """One shared tracker while the Streamlit server is running."""
#     return PerformanceTracker(), Teacher("Admin", TEACHER_ID, TEACHER_PASSWORD)


# tracker, teacher = get_data()


# def hero(title, subtitle):
#     st.markdown(f'<div class="hero"><b>{escape(title)}</b>{escape(subtitle)}</div>',
#                 unsafe_allow_html=True)


# def run_action(action, message):
#     """Run a change, then show success or the error."""
#     try:
#         action()
#     except (ValueError, OSError) as error:
#         st.error(str(error))
#     else:
#         st.session_state.flash = message
#         st.rerun()


# def report_card(student):
#     marks, attendance = student.marks, student.attendance
#     scores = marks.get_scores()

#     def bar(label, value):
#         return (f'<div class="row"><span>{label}</span><span>{value:.1f}%</span></div>'
#                 f'<div class="bar"><i style="width:{value}%"></i></div>')

#     html = (f'<div class="card"><div class="top"><div><h3>{escape(student.name)}</h3>'
#             f'Roll No: {escape(student.user_id)}<br>Result: <strong>{marks.result()}</strong></div>'
#             f'<div class="grade">{marks.grade().value if scores else "-"}</div></div>')
#     html += "".join(bar(subject, score) for subject, score in scores.items())
#     html += bar("Attendance", attendance.percentage())
#     if attendance.is_low():
#         html += '<div class="warn">Low attendance</div>'
#     if scores and marks.average() < 50:
#         html += '<div class="warn">Low marks</div>'
#     st.markdown(html + "</div>", unsafe_allow_html=True)


# def pick_student(key):
#     if not tracker.students:
#         st.info("No students yet. Add one in the Students tab.")
#         return None
#     roll_no = st.selectbox("Student", list(tracker.students), key=key,
#                            format_func=lambda r: str(tracker.students.get(r, r)))
#     return tracker.students.get(roll_no)


# def login_page():
#     hero("Student Management System", "Marks, attendance and report cards in one place.")
#     _, middle, _ = st.columns([1, 2, 1])
#     with middle, st.form("login"):
#         role = st.radio("I am a", ["Teacher", "Student"], horizontal=True)
#         user_id = st.text_input("ID or roll number").strip()
#         password = st.text_input("Password", type="password").strip()
#         if st.form_submit_button("Log in", type="primary", width="stretch"):
#             user = teacher if role == "Teacher" else tracker.students.get(user_id)
#             if user and user.user_id == user_id and user.check_password(password):
#                 st.session_state.user = (role, user_id)
#                 st.rerun()
#             st.error("Wrong ID or password.")


# def teacher_page():
#     hero(teacher.dashboard(), "Here is how your class is doing.")
#     stats = [("Students", len(tracker.students)),
#              ("Class average", f"{tracker.class_average():.1f}"),
#              ("Pass rate", f"{tracker.pass_percentage():.0f}%")]
#     st.markdown('<div class="stats">' + "".join(
#         f'<div class="stat">{label}<b>{value}</b></div>' for label, value in stats)
#         + "</div>", unsafe_allow_html=True)

#     overview, students, records, report = st.tabs(
#         ["Top students", "Students", "Marks and attendance", "Report card"])

#     with overview:
#         top = tracker.top_three()
#         if not top:
#             st.info("Enter marks to see the top three.")
#         for medal, s in zip("🥇🥈🥉", top):
#             st.progress(s.marks.average() / 100,
#                         text=f"{medal} {s.name}: {s.marks.average():.1f}")

#     with students:
#         query = st.text_input("Search by name")
#         found = tracker.search_by_name(query)
#         if found:
#             st.dataframe([{"Roll No": s.user_id, "Name": s.name} for s in found],
#                          width="stretch", hide_index=True)
#         else:
#             st.info("No students to show.")
#         add, edit = st.columns(2)
#         with add, st.form("add", clear_on_submit=True):
#             st.subheader("Add student")
#             name = st.text_input("Name").strip()
#             roll = st.text_input("Roll No").strip()
#             password = st.text_input("Password", type="password").strip()
#             if st.form_submit_button("Add student"):
#                 if name and roll and password:
#                     run_action(lambda: tracker.add_student(name, roll, password),
#                                "Student added")
#                 else:
#                     st.error("Fill in all three fields.")
#         with edit:
#             st.subheader("Edit or delete")
#             s = pick_student("edit")
#             if s:
#                 new_name = st.text_input("New name").strip()
#                 if st.button("Update name") and new_name:
#                     run_action(lambda: tracker.update_student(s.user_id, new_name),
#                                "Name updated")
#                 sure = st.checkbox("Yes, delete this student", key=f"sure{s.user_id}")
#                 if st.button("Delete student", disabled=not sure):
#                     run_action(lambda: tracker.delete_student(s.user_id),
#                                "Student deleted")

#     with records:
#         s = pick_student("records")
#         if s:
#             left, right = st.columns(2)
#             score = left.number_input(f"{SUBJECT} marks", 0.0, 100.0, step=1.0)
#             if left.button("Save marks", type="primary"):
#                 run_action(lambda: tracker.set_marks(s.user_id, score), "Marks saved")
#             percent = right.select_slider("Attendance for this class (%)",
#                                           ATTENDANCE_OPTIONS, value=100)
#             if right.button("Save attendance", type="primary"):
#                 run_action(lambda: tracker.mark_attendance(s.user_id, percent),
#                            "Attendance saved")

#     with report:
#         s = pick_student("report")
#         if s:
#             report_card(s)


# st.markdown(CSS, unsafe_allow_html=True)
# if "flash" in st.session_state:
#     st.toast(st.session_state.pop("flash"), icon="✅")

# if "user" not in st.session_state:
#     login_page()
# else:
#     role, user_id = st.session_state.user
#     if st.sidebar.button("Log out"):
#         del st.session_state.user
#         st.rerun()
#     if role == "Teacher":
#         teacher_page()
#     elif user_id in tracker.students:
#         student = tracker.students[user_id]
#         hero(student.dashboard(), "Your report card.")
#         report_card(student)
#     else:
#         st.warning("This account no longer exists. Please log out.")


"""Streamlit UI for the Student Management System. Run: streamlit run app.py"""

from html import escape

import streamlit as st

from backend import (
    ATTENDANCE_OPTIONS, SUBJECT, TEACHER_ID, TEACHER_PASSWORD,
    PerformanceTracker, Teacher,
)

st.set_page_config(page_title="Student Management System", page_icon="🎓",
                   layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;600&display=swap');
.stApp { font-family: 'Figtree', sans-serif; }
h1, h2, h3, .hero b, .stat b, .grade { font-family: 'Bricolage Grotesque', sans-serif !important; }
.hero { padding: 2.2rem; border-radius: 24px; color: #fff; margin-bottom: 1.2rem;
  background: linear-gradient(120deg, #1e2a78, #5b3fd6, #0f8b8d, #1e2a78);
  background-size: 300% 300%; animation: flow 12s ease infinite; }
.hero b { display: block; font-size: clamp(1.7rem, 4vw, 3rem); line-height: 1.1; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 1rem; }
.stat, .card { border: 1px solid rgba(128,128,128,.25); border-radius: 18px;
  padding: 1.2rem; background: rgba(128,128,128,.07); }
.stat b { display: block; font-size: 2.1rem; }
.stat { transition: transform .2s; } .stat:hover { transform: translateY(-4px); }
.card { max-width: 640px; margin: 1rem auto; animation: rise .5s ease; }
.top { display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
.grade { font-size: 2.6rem; font-weight: 800; width: 84px; height: 84px; flex: none;
  border-radius: 50%; border: 5px double currentColor; display: grid;
  place-items: center; animation: stamp .6s .3s both; }
.row { display: flex; justify-content: space-between; margin-top: 1.1rem; }
.bar { height: 10px; border-radius: 9px; background: rgba(128,128,128,.2); overflow: hidden; }
.bar i { display: block; height: 100%; border-radius: 9px;
  background: linear-gradient(90deg, #5b3fd6, #14b8a6); animation: fill 1.2s ease; }
.warn { margin-top: 1rem; padding: .6rem 1rem; border-radius: 10px;
  background: rgba(245,158,11,.18); }
.stButton button, .stFormSubmitButton button { border-radius: 12px; transition: transform .15s; }
.stButton button:hover, .stFormSubmitButton button:hover { transform: translateY(-2px); }
@keyframes flow { 50% { background-position: 100% 50%; } }
@keyframes rise { from { opacity: 0; transform: translateY(16px); } }
@keyframes stamp { from { opacity: 0; transform: scale(2) rotate(-25deg); } }
@keyframes fill { from { width: 0; } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
</style>
"""


@st.cache_resource
def get_data():
    """One shared tracker while the Streamlit server is running."""
    return PerformanceTracker(), Teacher("Admin", TEACHER_ID, TEACHER_PASSWORD)


tracker, teacher = get_data()


def hero(title, subtitle):
    st.markdown(f'<div class="hero"><b>{escape(title)}</b>{escape(subtitle)}</div>',
                unsafe_allow_html=True)


def run_action(action, message):
    """Run a change, then show success or the error."""
    try:
        action()
    except (ValueError, OSError) as error:
        st.error(str(error))
    else:
        st.session_state.flash = message
        st.rerun()


def report_card(student):
    marks, attendance = student.marks, student.attendance
    scores = marks.get_scores()

    def bar(label, value):
        return (f'<div class="row"><span>{label}</span><span>{value:.1f}%</span></div>'
                f'<div class="bar"><i style="width:{value}%"></i></div>')

    html = (f'<div class="card"><div class="top"><div><h3>{escape(student.name)}</h3>'
            f'Roll No: {escape(student.user_id)}<br>Result: <strong>{marks.result()}</strong></div>'
            f'<div class="grade">{marks.grade()}</div></div>')
    html += "".join(bar(subject, score) for subject, score in scores.items())
    html += bar("Attendance", attendance.percentage())
    if attendance.is_low():
        html += '<div class="warn">Low attendance</div>'
    if scores and marks.average() < 50:
        html += '<div class="warn">Low marks</div>'
    st.markdown(html + "</div>", unsafe_allow_html=True)


def pick_student(key):
    if not tracker.students:
        st.info("No students yet. Add one in the Students tab.")
        return None
    roll_no = st.selectbox("Student", list(tracker.students), key=key,
                           format_func=lambda r: str(tracker.students.get(r, r)))
    return tracker.students.get(roll_no)


def login_page():
    hero("Student Management System", "Marks, attendance and report cards in one place.")
    _, middle, _ = st.columns([1, 2, 1])
    with middle, st.form("login"):
        role = st.radio("I am a", ["Teacher", "Student"], horizontal=True)
        user_id = st.text_input("ID or roll number").strip()
        password = st.text_input("Password", type="password").strip()
        if st.form_submit_button("Log in", type="primary", width="stretch"):
            user = teacher if role == "Teacher" else tracker.students.get(user_id)
            if user and user.user_id == user_id and user.check_password(password):
                st.session_state.user = (role, user_id)
                st.rerun()
            st.error("Wrong ID or password.")


def teacher_page():
    hero(teacher.dashboard(), "Here is how your class is doing.")
    stats = [("Students", len(tracker.students)),
             ("Class average", f"{tracker.class_average():.1f}"),
             ("Pass rate", f"{tracker.pass_percentage():.0f}%")]
    st.markdown('<div class="stats">' + "".join(
        f'<div class="stat">{label}<b>{value}</b></div>' for label, value in stats)
        + "</div>", unsafe_allow_html=True)

    overview, students, records, report = st.tabs(
        ["Top students", "Students", "Marks and attendance", "Report card"])

    with overview:
        top = tracker.top_three()
        if not top:
            st.info("Enter marks to see the top three.")
        for medal, s in zip("🥇🥈🥉", top):
            st.progress(s.marks.average() / 100,
                        text=f"{medal} {s.name}: {s.marks.average():.1f}")

    with students:
        query = st.text_input("Search by name")
        found = tracker.search_by_name(query)
        if found:
            st.dataframe([{"Roll No": s.user_id, "Name": s.name} for s in found],
                         width="stretch", hide_index=True)
        else:
            st.info("No students to show.")
        add, edit = st.columns(2)
        with add, st.form("add", clear_on_submit=True):
            st.subheader("Add student")
            name = st.text_input("Name").strip()
            roll = st.text_input("Roll No").strip()
            password = st.text_input("Password", type="password").strip()
            if st.form_submit_button("Add student"):
                if name and roll and password:
                    run_action(lambda: tracker.add_student(name, roll, password),
                               "Student added")
                else:
                    st.error("Fill in all three fields.")
        with edit:
            st.subheader("Edit or delete")
            s = pick_student("edit")
            if s:
                new_name = st.text_input("New name").strip()
                if st.button("Update name") and new_name:
                    run_action(lambda: tracker.update_student(s.user_id, new_name),
                               "Name updated")
                sure = st.checkbox("Yes, delete this student", key=f"sure{s.user_id}")
                if st.button("Delete student", disabled=not sure):
                    run_action(lambda: tracker.delete_student(s.user_id),
                               "Student deleted")

    with records:
        s = pick_student("records")
        if s:
            left, right = st.columns(2)
            score = left.number_input(f"{SUBJECT} marks", 0.0, 100.0, step=1.0)
            if left.button("Save marks", type="primary"):
                run_action(lambda: tracker.set_marks(s.user_id, score), "Marks saved")
            percent = right.select_slider("Attendance for this class (%)",
                                          ATTENDANCE_OPTIONS, value=100)
            if right.button("Save attendance", type="primary"):
                run_action(lambda: tracker.mark_attendance(s.user_id, percent),
                           "Attendance saved")

    with report:
        s = pick_student("report")
        if s:
            report_card(s)


st.markdown(CSS, unsafe_allow_html=True)
if "flash" in st.session_state:
    st.toast(st.session_state.pop("flash"), icon="✅")

if "user" not in st.session_state:
    login_page()
else:
    role, user_id = st.session_state.user
    if st.sidebar.button("Log out"):
        del st.session_state.user
        st.rerun()
    if role == "Teacher":
        teacher_page()
    elif user_id in tracker.students:
        student = tracker.students[user_id]
        hero(student.dashboard(), "Your report card.")
        report_card(student)
    else:
        st.warning("This account no longer exists. Please log out.")