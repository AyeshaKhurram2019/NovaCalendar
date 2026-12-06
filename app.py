import streamlit as st
from datetime import datetime, date
import calendar

# Page Configuration
st.set_page_config(
    page_title="NovaCalendar Master Pro",
    page_icon="📅",
    layout="centered"
)

# High-End Modern CSS & Minimalist Dashboard Styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #070b14 0%, #0f172a 100%);
        color: #f8fafc;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .main-title {
        font-size: 2.2rem;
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
        font-size: 0.85rem;
        margin-bottom: 15px;
    }
    .glass-card {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.12);
        padding: 16px;
        border-radius: 16px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        backdrop-filter: blur(10px);
        margin-bottom: 15px;
    }
    .cal-table {
        width: 100%;
        border-collapse: collapse;
        text-align: center;
        background: rgba(15, 23, 42, 0.9);
        border-radius: 12px;
        overflow: hidden;
    }
    .cal-table th {
        background: #1e293b;
        color: #38bdf8;
        padding: 8px;
        font-size: 0.85rem;
    }
    .cal-table td {
        padding: 8px;
        border: 1px solid #334155;
        font-size: 0.9rem;
        color: #f8fafc;
        height: 45px;
        vertical-align: middle;
    }
    .today-highlight {
        background: linear-gradient(135deg, #38bdf8, #818cf8) !important;
        color: #0f172a !important;
        font-weight: bold;
        border-radius: 6px;
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.5);
    }
    .badge-item {
        background: rgba(129, 140, 248, 0.2);
        border-left: 3px solid #818cf8;
        padding: 8px 12px;
        border-radius: 6px;
        margin-bottom: 8px;
        font-size: 0.85rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session States
if "events" not in st.session_state:
    st.session_state.events = {}
if "birthdays" not in st.session_state:
    st.session_state.birthdays = {
        "2026-03-20": "🎂 Ali's Birthday"
    }
if "completed_tasks" not in st.session_state:
    st.session_state.completed_tasks = []

# Comprehensive Universal Events Database (Fixed + Multi-year mapped up to 2050)
def get_universal_events():
    events = {}
    # Fixed Date Global Holidays (2024 to 2050)
    for yr in range(2024, 2051):
        events[f"{yr}-01-01"] = "🎉 New Year's Day"
        events[f"{yr}-02-14"] = "💖 Valentine's Day"
        events[f"{yr}-03-23"] = "🇵🇰 Pakistan Day"
        events[f"{yr}-05-01"] = "🛠️ Labour Day"
        events[f"{yr}-08-14"] = "🇵🇰 Independence Day"
        events[f"{yr}-12-25"] = "🎄 Quaid-e-Azam Day & Christmas"
    
    # Major Islamic / Estimated Festival mappings (Sample accurate up to coming years)
    islamic_festivals = {
        "2026-03-20": "🌙 Eid-ul-Fitr",
        "2026-05-27": "🌙 Eid-ul-Adha",
        "2026-06-26": "🕋 Ashura (10 Muharram)",
        "2026-09-04": "🟢 Eid Milad-un-Nabi",
        "2027-03-10": "🌙 Eid-ul-Fitr",
        "2027-05-16": "🌙 Eid-ul-Adha",
        "2028-02-28": "🌙 Eid-ul-Fitr",
        "2028-05-05": "🌙 Eid-ul-Adha",
        "2029-02-17": "🌙 Eid-ul-Fitr",
        "2029-04-24": "🌙 Eid-ul-Adha",
        "2030-02-07": "🌙 Eid-ul-Fitr",
        "2030-04-14": "🌙 Eid-ul-Adha"
    }
    events.update(islamic_festivals)
    return events

universal_events = get_universal_events()

# Current Real Date
today_date = date.today()
current_year_real = today_date.year
current_month_real = today_date.month
current_day_real = today_date.day

if "nav_year" not in st.session_state:
    st.session_state.nav_year = current_year_real
if "nav_month" not in st.session_state:
    st.session_state.nav_month = current_month_real

months_list = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# --- SIDEBAR MENU (Three Lines / Drawer Style) ---
st.sidebar.markdown("### 🗂️ Nova Menu")
menu_choice = st.sidebar.radio("Navigation", ["📅 Calendar Dashboard", "➕ Add Event / Birthday", "✅ Completed Tasks", "🌙 Universal Events"])

st.sidebar.markdown("---")
st.sidebar.markdown("### 🎛️ Quick Toggles")
if st.sidebar.button("📌 Jump to Today", use_container_width=True):
    st.session_state.nav_year = current_year_real
    st.session_state.nav_month = current_month_real
    st.rerun()

active_year = st.session_state.nav_year
active_month = st.session_state.nav_month
active_month_name = months_list[active_month - 1]

# --- VIEW 1: CALENDAR DASHBOARD ---
if menu_choice == "📅 Calendar Dashboard":
    st.markdown('<p class="main-title">NovaCalendar 📅</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Clean Minimalist Schedule & Event Hub (2024 - 2050)</p>', unsafe_allow_html=True)

    # Top Monthly & Yearly Toggles Header
    col_t1, col_t2, col_t3, col_t4 = st.columns([1, 2, 2, 1])
    with col_t1:
        if st.button("◀ M", help="Previous Month"):
            if st.session_state.nav_month > 1:
                st.session_state.nav_month -= 1
            else:
                st.session_state.nav_month = 12
                if st.session_state.nav_year > 2024:
                    st.session_state.nav_year -= 1
            st.rerun()
    with col_t2:
        selected_m = st.selectbox("Month", options=months_list, index=active_month - 1, label_visibility="collapsed")
        new_m_num = months_list.index(selected_m) + 1
        if new_m_num != active_month:
            st.session_state.nav_month = new_m_num
            st.rerun()
    with col_t3:
        selected_y = st.selectbox("Year", options=list(range(2024, 2051)), index=list(range(2024, 2051)).index(active_year), label_visibility="collapsed")
        if selected_y != active_year:
            st.session_state.nav_year = selected_y
            st.rerun()
    with col_t4:
        if st.button("M ▶", help="Next Month"):
            if st.session_state.nav_month < 12:
                st.session_state.nav_month += 1
            else:
                st.session_state.nav_month = 1
                if st.session_state.nav_year < 2050:
                    st.session_state.nav_year += 1
            st.rerun()

    # Calendar Grid Card
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align: center; color: #38bdf8; margin-bottom: 10px;'>{active_month_name} {active_year}</h3>", unsafe_allow_html=True)

    cal_matrix = calendar.monthcalendar(active_year, active_month)
    cal_html = "<table class='cal-table'><tr><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th><th>Sun</th></tr>"

    for week in cal_matrix:
        cal_html += "<tr>"
        for day in week:
            if day == 0:
                cal_html += "<td style='color: #475569;'>-</td>"
            else:
                date_key = f"{active_year}-{active_month:02d}-{day:02d}"
                is_today = (active_year == current_year_real and active_month == current_month_real and day == current_day_real)
                
                has_events = date_key in st.session_state.events and len(st.session_state.events[date_key]) > 0
                has_bday = date_key in st.session_state.birthdays
                has_holiday = date_key in universal_events
                
                ind = ""
                if is_today: ind += "✨"
                if has_events: ind += "📌"
                if has_bday: ind += "🎂"
                if has_holiday: ind += "🌙"
                
                if is_today:
                    cal_html += f"<td class='today-highlight'><b>{day}</b><br><span style='font-size: 0.6rem;'>TODAY</span></td>"
                elif ind:
                    cal_html += f"<td style='background: rgba(129, 140, 248, 0.2); font-weight: bold; color: #38bdf8;'>{day}<br><span style='font-size: 0.6rem;'>{ind}</span></td>"
                else:
                    cal_html += f"<td>{day}</td>"
        cal_html += "</tr>"
    cal_html += "</table>"

    st.markdown(cal_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Quick Day Details Viewer
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🔍 Selected Date Quick Inspector")
    inspect_day = st.number_input("Day of Month", min_value=1, max_value=calendar.monthrange(active_year, active_month)[1], value=current_day_real if (active_year==current_year_real and active_month==current_month_real) else 1)
    inspect_date_str = f"{active_year}-{active_month:02d}-{inspect_day:02d}"
    
    st.markdown(f"**Date:** `{inspect_date_str}`")
    
    found_any = False
    if inspect_date_str in universal_events:
        st.markdown(f"<div class='badge-item'><b>Holiday:</b> {universal_events[inspect_date_str]}</div>", unsafe_allow_html=True)
        found_any = True
    if inspect_date_str in st.session_state.birthdays:
        st.markdown(f"<div class='badge-item'><b>Birthday:</b> {st.session_state.birthdays[inspect_date_str]}</div>", unsafe_allow_html=True)
        found_any = True
    if inspect_date_str in st.session_state.events and st.session_state.events[inspect_date_str]:
        for idx, ev in enumerate(st.session_state.events[inspect_date_str]):
            st.markdown(f"<div class='badge-item'><b>🕒 {ev['time']} — {ev['title']}</b><br>{ev['desc']}</div>", unsafe_allow_html=True)
            if st.button("Mark as Done ✅", key=f"done_{inspect_date_str}_{idx}"):
                st.session_state.completed_tasks.append(ev)
                st.session_state.events[inspect_date_str].pop(idx)
                st.rerun()
            found_any = True
            
    if not found_any:
        st.info("No events or birthdays on this date. Use the menu to add one!")
    st.markdown('</div>', unsafe_allow_html=True)

# --- VIEW 2: ADD EVENT / BIRTHDAY ---
elif menu_choice == "➕ Add Event / Birthday":
    st.markdown('<p class="main-title">➕ Add New Item</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Create Tasks, Events, or Birthdays</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    add_type = st.radio("Item Category", ["Task / Event", "Birthday"], horizontal=True)
    
    target_date = st.date_input("Select Date", date.today())
    target_date_str = str(target_date)
    
    if add_type == "Task / Event":
        ev_time = st.time_input("Reminder Time (Alarm)")
        ev_title = st.text_input("Event Title", placeholder="e.g., Project Presentation")
        ev_desc = st.text_area("Description / Notes", placeholder="Details...")
        
        if st.button("🚀 Save Event", use_container_width=True):
            if ev_title:
                if target_date_str not in st.session_state.events:
                    st.session_state.events[target_date_str] = []
                st.session_state.events[target_date_str].append({"time": str(ev_time)[:5], "title": ev_title, "desc": ev_desc})
                st.success("Event added successfully! 🎉")
            else:
                st.warning("Please enter a title.")
    else:
        b_name = st.text_input("Person's Name", placeholder="e.g., Sarah's Birthday")
        if st.button("🎂 Save Birthday", use_container_width=True):
            if b_name:
                st.session_state.birthdays[target_date_str] = f"🎂 {b_name}"
                st.success("Birthday saved! 🎈")
            else:
                st.warning("Please enter a name.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- VIEW 3: COMPLETED TASKS ---
elif menu_choice == "✅ Completed Tasks":
    st.markdown('<p class="main-title">✅ Completed Archive</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Review your finished tasks and achievements</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    if st.session_state.completed_tasks:
        for i, task in enumerate(st.session_state.completed_tasks):
            st.markdown(f"""
                <div class="badge-item" style="border-left-color: #22c55e;">
                    <s style="color: #94a3b8;"><b>🕒 {task['time']} — {task['title']}</b></s><br>
                    <span style="color: #64748b; font-size: 0.8rem;">{task['desc']}</span>
                </div>
            """, unsafe_allow_html=True)
        if st.button("Clear Archive", use_container_width=True):
            st.session_state.completed_tasks = []
            st.rerun()
    else:
        st.info("No completed tasks yet. Finish a task from the calendar view to see it here!")
    st.markdown('</div>', unsafe_allow_html=True)

# --- VIEW 4: UNIVERSAL EVENTS ---
elif menu_choice == "🌙 Universal Events":
    st.markdown('<p class="main-title">🌙 Universal & Global Events</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Default holidays, Eids, and major festivals (2024 - 2050)</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    for d_str, ev_name in sorted(universal_events.items()):
        st.markdown(f"""
            <div class="badge-item" style="border-left-color: #f43f5e;">
                <b>📅 {d_str}</b><br>{ev_name}
            </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
