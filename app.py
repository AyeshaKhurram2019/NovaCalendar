import streamlit as st
from datetime import datetime, date
import calendar

# Page Configuration
st.set_page_config(
    page_title="NovaCalendar Pro - Life & Diary Dashboard",
    page_icon="📅",
    layout="wide"
)

# High-End Custom CSS & Dark Theme
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #090d16 0%, #0f172a 100%);
        color: #f8fafc;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .main-title {
        font-size: 2.8rem;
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
        font-size: 1.05rem;
        margin-bottom: 25px;
    }
    .glass-card {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.15);
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }
    .event-badge {
        background: rgba(129, 140, 248, 0.2);
        border-left: 3px solid #818cf8;
        padding: 10px 14px;
        border-radius: 8px;
        margin-top: 8px;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# App Header
st.markdown('<p class="main-title">NovaCalendar Pro 📅✨</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Advanced Multi-Year Planner (Up to 2050) with Integrated Diary & Mood Tracker</p>', unsafe_allow_html=True)

# Initialize Storage in Session State
if "events" not in st.session_state:
    st.session_state.events = {}
if "diary" not in st.session_state:
    st.session_state.diary = {}
if "moods" not in st.session_state:
    st.session_state.moods = {}

# Sidebar Controls for Year & Month Toggling (Up to 2050)
st.sidebar.markdown("### 🎛️ Navigation & Controls")
selected_year = st.sidebar.selectbox("Select Year", options=list(range(2024, 2051)), index=0)
selected_month_name = st.sidebar.selectbox(
    "Select Month", 
    options=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
)

month_num = list(calendar.month_name).index(selected_month_name)

# Main Dashboard Layout (2 Columns)
col_left, col_right = st.columns([1.2, 0.8], gap="large")

with col_left:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader(f"🗓️ Calendar View: {selected_month_name} {selected_year}")
    
    cal = calendar.monthcalendar(selected_year, month_num)
    days_header = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    cols = st.columns(7)
    for idx, day_name in enumerate(days_header):
        cols[idx].markdown(f"<p style='text-align:center; font-weight:bold; color:#38bdf8;'>{day_name}</p>", unsafe_allow_html=True)
    
    for week in cal:
        week_cols = st.columns(7)
        for idx, day in enumerate(week):
            if day == 0:
                week_cols[idx].markdown("<p style='text-align:center; color:#475569;'>-</p>", unsafe_allow_html=True)
            else:
                date_key = f"{selected_year}-{month_num:02d}-{day:02d}"
                has_events = date_key in st.session_state.events and len(st.session_state.events[date_key]) > 0
                has_diary = date_key in st.session_state.diary and st.session_state.diary[date_key] != ""
                
                indicator = ""
                if has_events: indicator += "📌"
                if has_diary: indicator += "📖"
                
                if indicator:
                    week_cols[idx].markdown(f"<p style='text-align:center; background:rgba(129, 140, 248, 0.3); color:white; border-radius:6px; font-weight:bold; font-size:0.85rem;'>{day}<br>{indicator}</p>", unsafe_allow_html=True)
                else:
                    week_cols[idx].markdown(f"<p style='text-align:center; color:#cbd5e1;'>{day}</p>", unsafe_allow_html=True)
                    
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Tabs for Managing Events vs Daily Diary
    tab_event, tab_diary = st.tabs(["📌 Events & Tasks", "📖 Daily Diary & Mood"])
    
    chosen_day = st.number_input("Day of Month", min_value=1, max_value=calendar.monthrange(selected_year, month_num)[1], value=1)
    target_date_str = f"{selected_year}-{month_num:02d}-{chosen_day:02d}"
    
    with tab_event:
        st.markdown(f"**Date:** `{target_date_str}`")
        event_time = st.time_input("Time")
        event_title = st.text_input("Event Title", placeholder="e.g., Project Milestone")
        event_desc = st.text_area("Notes", placeholder="Details...")
        
        if st.button("➕ Add Event", use_container_width=True):
            if event_title:
                if target_date_str not in st.session_state.events:
                    st.session_state.events[target_date_str] = []
                st.session_state.events[target_date_str].append({"time": str(event_time)[:5], "title": event_title, "desc": event_desc})
                st.success("Event added! 🎉")
            else:
                st.warning("Enter a title.")
                
        st.markdown("---")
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
        else:
            st.info("No events on this date.")

    with tab_diary:
        st.markdown(f"**Diary Date:** `{target_date_str}`")
        current_mood = st.selectbox("Today's Mood", ["🚀 Super Productive", "😌 Calm & Relaxed", "💡 Creative & Inspired", "☕ Chill & Cozy", "🔥 Focused"], key=f"mood_{target_date_str}")
        
        existing_diary = st.session_state.diary.get(target_date_str, "")
        diary_entry = st.text_area("Write your daily reflections...", value=existing_diary, height=120, key=f"diary_{target_date_str}")
        
        if st.button("💾 Save Diary Entry", use_container_width=True):
            st.session_state.diary[target_date_str] = diary_entry
            st.session_state.moods[target_date_str] = current_mood
            st.success("Diary saved securely! 📖✨")
            
    st.markdown('</div>', unsafe_allow_html=True)
        
