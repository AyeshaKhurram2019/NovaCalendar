import streamlit as st
from datetime import datetime, date
import calendar

# Page Configuration
st.set_page_config(
    page_title="NovaCalendar Ultimate Pro",
    page_icon="📅",
    layout="centered"
)

# High-End Modern CSS & Responsive Calendar Styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #090d16 0%, #0f172a 100%);
        color: #f8fafc;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0px;
    }
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 0.95rem;
        margin-bottom: 20px;
    }
    .glass-card {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(148, 163, 184, 0.15);
        padding: 16px;
        border-radius: 16px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        backdrop-filter: blur(10px);
        margin-bottom: 15px;
    }
    /* Calendar Grid Styling */
    .cal-table {
        width: 100%;
        border-collapse: collapse;
        text-align: center;
        background: rgba(15, 23, 42, 0.85);
        border-radius: 12px;
        overflow: hidden;
    }
    .cal-table th {
        background: #1e293b;
        color: #38bdf8;
        padding: 10px;
        font-size: 0.9rem;
    }
    .cal-table td {
        padding: 10px;
        border: 1px solid #334155;
        font-size: 0.95rem;
        color: #f8fafc;
        height: 50px;
        vertical-align: middle;
    }
    .today-highlight {
        background: linear-gradient(135deg, #38bdf8, #818cf8) !important;
        color: #0f172a !important;
        font-weight: bold;
        border-radius: 8px;
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.5);
    }
    .event-badge {
        background: rgba(129, 140, 248, 0.25);
        border-left: 3px solid #818cf8;
        padding: 8px 12px;
        border-radius: 6px;
        margin-top: 8px;
        font-size: 0.85rem;
    }
    .holiday-badge {
        background: rgba(244, 63, 94, 0.2);
        border-left: 3px solid #f43f5e;
        padding: 8px 12px;
        border-radius: 6px;
        margin-top: 8px;
        font-size: 0.85rem;
        color: #fda4af;
    }
    </style>
""", unsafe_allow_html=True)

# App Header
st.markdown('<p class="main-title">NovaCalendar Ultimate 📅✨</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Smart Multi-Year Planner with Universal Events, Birthdays & Auto-Today Highlighting</p>', unsafe_allow_html=True)

# Initialize Session States
if "events" not in st.session_state:
    st.session_state.events = {}
if "birthdays" not in st.session_state:
    st.session_state.birthdays = {
        "2026-03-20": "🎂 Ali's Birthday",
        "2026-07-14": "🎂 Sara's Birthday",
        "2026-12-25": "🎂 Quaid-e-Azam Day & Birthday"
    }

# Pre-defined Universal & Islamic Events (Sample for demo up to 2026/2027)
universal_events = {
    "2026-03-20": "🌙 Eid-ul-Fitr (Expected)",
    "2026-05-27": "🌙 Eid-ul-Adha (Expected)",
    "2026-01-01": "🎉 New Year's Day",
    "2026-08-14": "🇵🇰 Independence Day Pakistan",
    "2027-03-10": "🌙 Eid-ul-Fitr (Expected)",
    "2027-05-16": "🌙 Eid-ul-Adha (Expected)"
}

# Current Real Date
today_date = date.today()
current_year_real = today_date.year
current_month_real = today_date.month
current_day_real = today_date.day

# Sidebar Controls for Year & Month Toggling (2024 - 2050)
st.sidebar.markdown("### 🎛️ Navigation Panel")
selected_year = st.sidebar.selectbox("Select Year", options=list(range(2024, 2051)), index=list(range(2024, 2051)).index(current_year_real) if current_year_real <= 2050 else 0)

months_list = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
selected_month_name = st.sidebar.selectbox("Select Month", options=months_list, index=current_month_real - 1)

month_num = months_list.index(selected_month_name) + 1

# Quick Jump to Today Button
if st.sidebar.button("📌 Jump to Today", use_container_width=True):
    selected_year = current_year_real
    selected_month_name = months_list[current_month_real - 1]
    st.rerun()

# Calendar View Card
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader(f"🗓️ {selected_month_name} {selected_year}")

cal_matrix = calendar.monthcalendar(selected_year, month_num)
cal_html = "<table class='cal-table'><tr><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th><th>Sun</th></tr>"

for week in cal_matrix:
    cal_html += "<tr>"
    for day in week:
        if day == 0:
            cal_html += "<td style='color: #475569;'>-</td>"
        else:
            date_key = f"{selected_year}-{month_num:02d}-{day:02d}"
            
            # Check if it's today
            is_today = (selected_year == current_year_real and month_num == current_month_real and day == current_day_real)
            
            has_events = date_key in st.session_state.events and len(st.session_state.events[date_key]) > 0
            has_bday = date_key in st.session_state.birthdays
            has_holiday = date_key in universal_events
            
            indicators = ""
            if is_today:
                indicators += " ✨"
            if has_events: 
                indicators += " 📌"
            if has_bday: 
                indicators += " 🎂"
            if has_holiday: 
                indicators += " 🌙"
            
            if is_today:
                cal_html += f"<td class='today-highlight'><b>{day}</b><br><span style='font-size: 0.65rem;'>TODAY</span></td>"
            elif indicators:
                cal_html += f"<td style='background: rgba(129, 140, 248, 0.2); font-weight: bold; color: #38bdf8;'>{day}<br><span style='font-size: 0.65rem;'>{indicators}</span></td>"
            else:
                cal_html += f"<td>{day}</td>"
    cal_html += "</tr>"
cal_html += "</table>"

st.markdown(cal_html, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Event, Birthday & Task Management Section
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
tab_manage, tab_view = st.tabs(["✍️ Add Events & Birthdays", "🔍 Date Inspector & Universal Events"])

chosen_day = st.number_input("Select Day of Month", min_value=1, max_value=calendar.monthrange(selected_year, month_num)[1], value=current_day_real if (selected_year == current_year_real and month_num == current_month_real) else 1)
target_date_str = f"{selected_year}-{month_num:02d}-{chosen_day:02d}"

with tab_manage:
    st.markdown(f"**Adding items for:** `{target_date_str}`")
    
    item_type = st.radio("Select Type", ["Task / Event", "Birthday", "Universal Holiday"], horizontal=True)
    
    if item_type == "Task / Event":
        event_time = st.time_input("Time")
        event_title = st.text_input("Event Title", placeholder="e.g., Meeting, Project Deadline")
        event_desc = st.text_area("Details", placeholder="Notes...")
        
        if st.button("➕ Save Event", use_container_width=True):
            if event_title:
                if target_date_str not in st.session_state.events:
                    st.session_state.events[target_date_str] = []
                st.session_state.events[target_date_str].append({"time": str(event_time)[:5], "title": event_title, "desc": event_desc})
                st.success("Event added successfully! 🎉")
                st.rerun()
            else:
                st.warning("Please enter a title.")
                
    elif item_type == "Birthday":
        bday_name = st.text_input("Whose Birthday?", placeholder="e.g., Mom's Birthday")
        if st.button("🎂 Save Birthday", use_container_width=True):
            if bday_name:
                st.session_state.birthdays[target_date_str] = f"🎂 {bday_name}"
                st.success("Birthday saved! 🎈")
                st.rerun()
            else:
                st.warning("Please enter a name.")
                
    elif item_type == "Universal Holiday":
        holiday_name = st.text_input("Holiday / Global Event Name", placeholder="e.g., Eid-ul-Fitr")
        if st.button("🌙 Save Universal Event", use_container_width=True):
            if holiday_name:
                universal_events[target_date_str] = f"🌙 {holiday_name}"
                st.success("Universal event saved! ✨")
                st.rerun()

with tab_view:
    st.markdown(f"### 📋 Inspector for `{target_date_str}`")
    st.markdown("---")
    
    # Check Universal Events / Holidays
    if target_date_str in universal_events:
        st.markdown(f"<div class='holiday-badge'><b>Universal Event:</b> {universal_events[target_date_str]}</div>", unsafe_allow_html=True)
        
    # Check Birthdays
    if target_date_str in st.session_state.birthdays:
        st.markdown(f"<div class='event-badge'><b>Birthday:</b> {st.session_state.birthdays[target_date_str]}</div>", unsafe_allow_html=True)
        
    # Check Custom Events
    if target_date_str in st.session_state.events and st.session_state.events[target_date_str]:
        for i, ev in enumerate(st.session_state.events[target_date_str]):
            st.markdown(f"""
                <div class="event-badge">
                    <b>🕒 {ev['time']} — {ev['title']}</b><br>
                    <span style="color: #94a3b8; font-size: 0.85rem;">{ev['desc']}</span>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Delete Event", key=f"del_ev_{target_date_str}_{i}"):
                st.session_state.events[target_date_str].pop(i)
                st.rerun()
    elif target_date_str not in universal_events and target_date_str not in st.session_state.birthdays:
        st.info("No special events or tasks scheduled for this specific date.")

st.markdown('</div>', unsafe_allow_html=True)
