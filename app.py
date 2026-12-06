import streamlit as st
from datetime import date

# Page Configuration
st.set_page_config(
    page_title="NovaCalendar - Advanced Planner",
    page_icon="📅",
    layout="centered"
)

# High-End Custom CSS & Glassmorphic Styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #090d16 0%, #111c38 100%);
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
        letter-spacing: -1px;
    }
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.05rem;
        margin-bottom: 35px;
    }
    .card-container {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(148, 163, 184, 0.15);
        padding: 24px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.4);
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }
    .event-card {
        background: rgba(15, 23, 42, 0.7);
        border-left: 4px solid #818cf8;
        padding: 15px 18px;
        border-radius: 12px;
        margin-bottom: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        transition: transform 0.2s ease;
    }
    .event-card:hover {
        transform: translateY(-2px);
    }
    </style>
""", unsafe_allow_html=True)

# App Header
st.markdown('<p class="main-title">NovaCalendar 📅✨</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Next-generation high-end schedule & event management dashboard.</p>', unsafe_allow_html=True)

# Initialize Events Session State
if "events" not in st.session_state:
    st.session_state.events = {}

# Dashboard Layout
tab1, tab2 = st.tabs(["📌 Create & Manage", "🗓️ Schedule Viewer"])

with tab1:
    st.markdown('<div class="card-container">', unsafe_allow_html=True)
    st.subheader("✍️ Add New Agenda Item")
    
    col_date, col_time = st.columns(2)
    with col_date:
        selected_date = st.date_input("Event Date", date.today())
    with col_time:
        event_time = st.time_input("Event Time")
        
    event_title = st.text_input("Event Title", placeholder="e.g., Project Deadline, Workout, Meeting")
    event_desc = st.text_area("Description / Notes", placeholder="Add important details...")
    
    if st.button("🚀 Save Event to Schedule", use_container_width=True):
        if event_title:
            date_str = str(selected_date)
            if date_str not in st.session_state.events:
                st.session_state.events[date_str] = []
            
            st.session_state.events[date_str].append({
                "time": str(event_time)[:5],
                "title": event_title,
                "desc": event_desc
            })
            st.success("Event successfully scheduled! 🎉")
        else:
            st.warning("Please enter a valid event title.")
    st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="card-container">', unsafe_allow_html=True)
    st.subheader("🔍 Filter & View Agenda")
    view_date = st.date_input("Select Date to View", date.today(), key="view_picker")
    view_date_str = str(view_date)
    
    st.markdown(f"### 🗓️ Agenda for {view_date_str}")
    st.markdown("---")
    
    if view_date_str in st.session_state.events and st.session_state.events[view_date_str]:
        for i, ev in enumerate(st.session_state.events[view_date_str]):
            st.markdown(f"""
                <div class="event-card">
                    <h4 style="margin: 0 0 5px 0; color: #38bdf8;">🕒 {ev['time']} — {ev['title']}</h4>
                    <p style="color: #cbd5e1; margin: 0; font-size: 0.95rem;">{ev['desc'] if ev['desc'] else 'No additional description provided.'}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button("🗑️ Delete", key=f"del_{view_date_str}_{i}"):
                st.session_state.events[view_date_str].pop(i)
                st.rerun()
    else:
        st.info("No events scheduled for this day. Your schedule is completely clear! ☕")
    st.markdown('</div>', unsafe_allow_html=True)
