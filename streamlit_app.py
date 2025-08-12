import streamlit as st
import pandas as pd
import json
from typing import List, Dict, Optional
import plotly.express as px
import plotly.graph_objects as go
from mentor_mentee import (
    MentorMenteeMatchingEngine, 
    Mentor, 
    Mentee, 
    IndustryType, 
    ExperienceLevel,
    MatchResult
)

# Configure Streamlit page
st.set_page_config(
    page_title="Mentor-Mentee Matching System",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'engine' not in st.session_state:
    st.session_state.engine = MentorMenteeMatchingEngine()
if 'sample_data_loaded' not in st.session_state:
    st.session_state.sample_data_loaded = False

def load_sample_data():
    """Load sample data into the matching engine."""
    engine = st.session_state.engine
    
    # Sample mentors
    sample_mentors = [
        {
            "id": "M001",
            "name": "Dr. Sarah Chen",
            "designation": "Senior AI Research Scientist",
            "industry": IndustryType.TECHNOLOGY,
            "experience_years": 12,
            "skills": ["Python", "Machine Learning", "Deep Learning", "Research", "Mentoring"],
            "availability": True,
            "max_mentees": 3,
            "current_mentees": [],
            "preferred_mentee_level": ["beginner", "intermediate"],
            "location": "San Francisco",
            "bio": "PhD in Computer Science, 12+ years in AI/ML research at top tech companies"
        },
        {
            "id": "M002",
            "name": "Michael Rodriguez",
            "designation": "Investment Banking VP",
            "industry": IndustryType.FINANCE,
            "experience_years": 15,
            "skills": ["Financial Modeling", "Investment Analysis", "Risk Management", "Leadership"],
            "availability": True,
            "max_mentees": 2,
            "current_mentees": [],
            "preferred_mentee_level": ["intermediate", "advanced"],
            "location": "New York",
            "bio": "15 years in investment banking, specialized in M&A and corporate finance"
        },
        {
            "id": "M003",
            "name": "Dr. Emily Watson",
            "designation": "Healthcare Operations Director",
            "industry": IndustryType.HEALTHCARE,
            "experience_years": 10,
            "skills": ["Healthcare Management", "Operations", "Strategy", "Team Leadership"],
            "availability": True,
            "max_mentees": 2,
            "current_mentees": [],
            "preferred_mentee_level": ["beginner", "intermediate", "advanced"],
            "location": "Boston",
            "bio": "Healthcare operations expert with experience in hospital management"
        },
        {
            "id": "M004",
            "name": "Lisa Zhang",
            "designation": "Marketing Director",
            "industry": IndustryType.MARKETING,
            "experience_years": 8,
            "skills": ["Digital Marketing", "Brand Strategy", "Social Media", "Analytics"],
            "availability": True,
            "max_mentees": 3,
            "current_mentees": [],
            "preferred_mentee_level": ["beginner", "intermediate"],
            "location": "Los Angeles",
            "bio": "Marketing expert with focus on digital strategies and brand development"
        }
    ]
    
    for mentor_data in sample_mentors:
        mentor = Mentor(**mentor_data)
        engine.add_mentor(mentor)
    
    # Sample mentees
    sample_mentees = [
        {
            "id": "ME001",
            "name": "Alex Kumar",
            "batch": "2024-A",
            "industry_preference": [IndustryType.TECHNOLOGY],
            "career_goals": ["Become an AI researcher", "Publish research papers"],
            "current_level": "beginner",
            "skills_to_develop": ["Python", "Machine Learning", "Research Methodology"],
            "location": "Remote",
            "background": "Computer Science graduate, interested in AI research",
            "specific_requirements": "Need guidance on transitioning from software development to AI research"
        },
        {
            "id": "ME002",
            "name": "Jessica Park",
            "batch": "2024-A",
            "industry_preference": [IndustryType.FINANCE],
            "career_goals": ["Break into investment banking", "Learn financial modeling"],
            "current_level": "intermediate",
            "skills_to_develop": ["Financial Modeling", "Investment Analysis", "Excel"],
            "location": "New York",
            "background": "MBA graduate with 2 years in corporate finance",
            "specific_requirements": "Want to transition to investment banking from corporate finance"
        },
        {
            "id": "ME003",
            "name": "David Thompson",
            "batch": "2024-B",
            "industry_preference": [IndustryType.HEALTHCARE],
            "career_goals": ["Healthcare administration", "Hospital management"],
            "current_level": "beginner",
            "skills_to_develop": ["Healthcare Management", "Operations", "Leadership"],
            "location": "Boston",
            "background": "Healthcare degree, new to management roles",
            "specific_requirements": "Need guidance on healthcare operations and management"
        }
    ]
    
    for mentee_data in sample_mentees:
        mentee = Mentee(**mentee_data)
        engine.add_mentee(mentee)
    
    st.session_state.sample_data_loaded = True

def display_mentor_form():
    """Display form to add a new mentor."""
    st.subheader("Add New Mentor")
    
    with st.form("mentor_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            mentor_id = st.text_input("Mentor ID", placeholder="M001")
            name = st.text_input("Full Name", placeholder="Dr. Sarah Chen")
            designation = st.text_input("Designation", placeholder="Senior Software Engineer")
            industry = st.selectbox("Industry", options=[ind.value for ind in IndustryType])
            experience_years = st.number_input("Years of Experience", min_value=0, max_value=50, value=5)
            location = st.text_input("Location", placeholder="San Francisco")
        
        with col2:
            skills = st.text_area("Skills (comma-separated)", placeholder="Python, Machine Learning, Leadership")
            max_mentees = st.number_input("Maximum Mentees", min_value=1, max_value=10, value=2)
            preferred_levels = st.multiselect("Preferred Mentee Levels", 
                                            options=["beginner", "intermediate", "advanced"],
                                            default=["beginner", "intermediate"])
            bio = st.text_area("Bio", placeholder="Brief professional background...")
        
        submitted = st.form_submit_button("Add Mentor")
        
        if submitted:
            if mentor_id and name and designation:
                try:
                    skills_list = [skill.strip() for skill in skills.split(",") if skill.strip()]
                    industry_enum = IndustryType(industry)
                    
                    mentor = Mentor(
                        id=mentor_id,
                        name=name,
                        designation=designation,
                        industry=industry_enum,
                        experience_years=experience_years,
                        skills=skills_list,
                        availability=True,
                        max_mentees=max_mentees,
                        current_mentees=[],
                        preferred_mentee_level=preferred_levels,
                        location=location,
                        bio=bio
                    )
                    
                    st.session_state.engine.add_mentor(mentor)
                    st.success(f"Successfully added mentor: {name}")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error adding mentor: {str(e)}")
            else:
                st.error("Please fill in all required fields (ID, Name, Designation)")

def display_mentee_form():
    """Display form to add a new mentee."""
    st.subheader("Add New Mentee")
    
    with st.form("mentee_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            mentee_id = st.text_input("Mentee ID", placeholder="ME001")
            name = st.text_input("Full Name", placeholder="Alex Kumar")
            batch = st.text_input("Batch", placeholder="2024-A")
            current_level = st.selectbox("Current Level", options=["beginner", "intermediate", "advanced"])
            location = st.text_input("Location", placeholder="Remote")
        
        with col2:
            industry_prefs = st.multiselect("Industry Preferences", 
                                          options=[ind.value for ind in IndustryType],
                                          default=["technology"])
            career_goals = st.text_area("Career Goals (comma-separated)", 
                                      placeholder="Become a data scientist, Learn ML")
            skills_to_develop = st.text_area("Skills to Develop (comma-separated)", 
                                           placeholder="Python, Machine Learning")
            background = st.text_area("Background", placeholder="Computer Science graduate...")
            specific_requirements = st.text_area("Specific Requirements", 
                                                placeholder="Need guidance on career transition...")
        
        submitted = st.form_submit_button("Add Mentee")
        
        if submitted:
            if mentee_id and name and batch:
                try:
                    career_goals_list = [goal.strip() for goal in career_goals.split(",") if goal.strip()]
                    skills_list = [skill.strip() for skill in skills_to_develop.split(",") if skill.strip()]
                    industry_enums = [IndustryType(ind) for ind in industry_prefs]
                    
                    mentee = Mentee(
                        id=mentee_id,
                        name=name,
                        batch=batch,
                        industry_preference=industry_enums,
                        career_goals=career_goals_list,
                        current_level=current_level,
                        skills_to_develop=skills_list,
                        location=location,
                        background=background,
                        specific_requirements=specific_requirements
                    )
                    
                    st.session_state.engine.add_mentee(mentee)
                    st.success(f"Successfully added mentee: {name}")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Error adding mentee: {str(e)}")
            else:
                st.error("Please fill in all required fields (ID, Name, Batch)")

def display_mentors_table():
    """Display mentors in a table format."""
    engine = st.session_state.engine
    
    if not engine.mentors:
        st.info("No mentors added yet. Add some mentors to get started!")
        return
    
    mentors_data = []
    for mentor in engine.mentors.values():
        mentors_data.append({
            "ID": mentor.id,
            "Name": mentor.name,
            "Designation": mentor.designation,
            "Industry": mentor.industry.value,
            "Experience": f"{mentor.experience_years} years",
            "Skills": ", ".join(mentor.skills[:3]) + ("..." if len(mentor.skills) > 3 else ""),
            "Available Slots": mentor.available_slots,
            "Max Mentees": mentor.max_mentees,
            "Location": mentor.location
        })
    
    df = pd.DataFrame(mentors_data)
    st.dataframe(df, use_container_width=True)

def display_mentees_table():
    """Display mentees in a table format."""
    engine = st.session_state.engine
    
    if not engine.mentees:
        st.info("No mentees added yet. Add some mentees to get started!")
        return
    
    mentees_data = []
    for mentee in engine.mentees.values():
        assigned_mentor = "Not Assigned"
        if mentee.assigned_mentor and mentee.assigned_mentor in engine.mentors:
            assigned_mentor = engine.mentors[mentee.assigned_mentor].name
        
        mentees_data.append({
            "ID": mentee.id,
            "Name": mentee.name,
            "Batch": mentee.batch,
            "Level": mentee.current_level,
            "Industry Preferences": ", ".join([ind.value for ind in mentee.industry_preference]),
            "Skills to Develop": ", ".join(mentee.skills_to_develop[:3]) + ("..." if len(mentee.skills_to_develop) > 3 else ""),
            "Assigned Mentor": assigned_mentor,
            "Location": mentee.location
        })
    
    df = pd.DataFrame(mentees_data)
    st.dataframe(df, use_container_width=True)

def display_matching_interface():
    """Display the matching interface."""
    engine = st.session_state.engine
    
    if not engine.mentees or not engine.mentors:
        st.warning("Please add both mentors and mentees before running matches.")
        return
    
    st.subheader("Find Matches")
    
    # Individual matching
    st.write("### Individual Matching")
    unassigned_mentees = [m for m in engine.mentees.values() if not m.assigned_mentor]
    
    if not unassigned_mentees:
        st.info("All mentees are already assigned to mentors!")
    else:
        selected_mentee = st.selectbox(
            "Select a mentee to find matches for:",
            options=[f"{m.name} ({m.id})" for m in unassigned_mentees]
        )
        
        if st.button("Find Matches"):
            mentee_id = selected_mentee.split("(")[1].split(")")[0]
            matches = engine.find_matches_for_mentee(mentee_id, top_k=5)
            
            if matches:
                st.write(f"**Top matches for {engine.mentees[mentee_id].name}:**")
                
                for i, match in enumerate(matches, 1):
                    mentor = engine.mentors[match.mentor_id]
                    
                    with st.expander(f"{i}. {mentor.name} - Score: {match.score:.3f}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Designation:** {mentor.designation}")
                            st.write(f"**Industry:** {mentor.industry.value}")
                            st.write(f"**Experience:** {mentor.experience_years} years")
                            st.write(f"**Location:** {mentor.location}")
                            st.write(f"**Available Slots:** {mentor.available_slots}")
                        
                        with col2:
                            st.write("**Match Factors:**")
                            for factor, score in match.match_factors.items():
                                st.write(f"- {factor.replace('_', ' ').title()}: {score:.2f}")
                            
                            if st.button(f"Assign {mentor.name}", key=f"assign_{match.mentor_id}"):
                                if engine.assign_mentor(mentee_id, match.mentor_id):
                                    st.success(f"Successfully assigned {mentor.name} to {engine.mentees[mentee_id].name}")
                                    st.rerun()
                                else:
                                    st.error("Failed to assign mentor")
            else:
                st.warning("No suitable matches found for this mentee.")
    
    # Auto-matching
    st.write("### Auto-Match All Mentees")
    if st.button("Auto-Match All Unassigned Mentees"):
        assignments = engine.auto_match_all_mentees()
        
        if assignments:
            st.success(f"Successfully matched {len(assignments)} mentees!")
            
            for mentee_id, match in assignments.items():
                mentee = engine.mentees[mentee_id]
                mentor = engine.mentors[match.mentor_id]
                st.write(f"✅ {mentee.name} ➜ {mentor.name} (Score: {match.score:.3f})")
            
            st.rerun()
        else:
            st.warning("No suitable matches found for auto-assignment.")

def display_analytics():
    """Display analytics and visualizations."""
    engine = st.session_state.engine
    
    if not engine.mentors and not engine.mentees:
        st.info("Add mentors and mentees to see analytics.")
        return
    
    # Generate report
    report = engine.get_matching_report()
    summary = report["summary"]
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Mentors", summary["total_mentors"])
    
    with col2:
        st.metric("Total Mentees", summary["total_mentees"])
    
    with col3:
        st.metric("Assignment Rate", f"{summary['assignment_rate']:.1%}")
    
    with col4:
        st.metric("Mentor Utilization", f"{summary['utilization_rate']:.1%}")
    
    # Industry distribution
    if engine.mentors:
        st.subheader("Industry Distribution")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Mentors by Industry**")
            mentor_industries = [mentor.industry.value for mentor in engine.mentors.values()]
            mentor_industry_counts = pd.Series(mentor_industries).value_counts()
            
            fig_mentors = px.pie(
                values=mentor_industry_counts.values,
                names=mentor_industry_counts.index,
                title="Mentor Industry Distribution"
            )
            st.plotly_chart(fig_mentors, use_container_width=True)
        
        with col2:
            if engine.mentees:
                st.write("**Mentee Industry Preferences**")
                mentee_industries = []
                for mentee in engine.mentees.values():
                    mentee_industries.extend([ind.value for ind in mentee.industry_preference])
                
                if mentee_industries:
                    mentee_industry_counts = pd.Series(mentee_industries).value_counts()
                    
                    fig_mentees = px.pie(
                        values=mentee_industry_counts.values,
                        names=mentee_industry_counts.index,
                        title="Mentee Industry Preferences"
                    )
                    st.plotly_chart(fig_mentees, use_container_width=True)
    
    # Mentor utilization
    if engine.mentors:
        st.subheader("Mentor Utilization")
        
        utilization_data = []
        for mentor in engine.mentors.values():
            utilization_data.append({
                "Mentor": mentor.name,
                "Current Mentees": len(mentor.current_mentees),
                "Max Capacity": mentor.max_mentees,
                "Utilization %": (len(mentor.current_mentees) / mentor.max_mentees) * 100
            })
        
        df_util = pd.DataFrame(utilization_data)
        
        fig_util = px.bar(
            df_util,
            x="Mentor",
            y=["Current Mentees", "Max Capacity"],
            title="Mentor Capacity Utilization",
            barmode="group"
        )
        st.plotly_chart(fig_util, use_container_width=True)
    
    # Recent matches
    if engine.match_history:
        st.subheader("Recent Matches")
        
        recent_matches = engine.match_history[-10:]  # Last 10 matches
        matches_data = []
        
        for match in recent_matches:
            mentee = engine.mentees.get(match.mentee_id)
            mentor = engine.mentors.get(match.mentor_id)
            
            if mentee and mentor:
                matches_data.append({
                    "Mentee": mentee.name,
                    "Mentor": mentor.name,
                    "Score": f"{match.score:.3f}",
                    "Industry Match": f"{match.match_factors.get('industry_match', 0):.2f}",
                    "Skills Overlap": f"{match.match_factors.get('skills_overlap', 0):.2f}"
                })
        
        if matches_data:
            df_matches = pd.DataFrame(matches_data)
            st.dataframe(df_matches, use_container_width=True)

def main():
    """Main Streamlit application."""
    st.title("🎯 Mentor-Mentee Matching System")
    st.markdown("---")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    
    # Load sample data button
    if not st.session_state.sample_data_loaded:
        if st.sidebar.button("Load Sample Data"):
            load_sample_data()
            st.sidebar.success("Sample data loaded!")
            st.rerun()
    else:
        st.sidebar.success("Sample data loaded ✅")
    
    # Navigation options
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["Dashboard", "Add Mentor", "Add Mentee", "View Mentors", "View Mentees", "Matching", "Analytics"]
    )
    
    # Display selected page
    if page == "Dashboard":
        st.header("Dashboard")
        
        engine = st.session_state.engine
        
        # Quick stats
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Mentors", len(engine.mentors))
        
        with col2:
            st.metric("Total Mentees", len(engine.mentees))
        
        with col3:
            assigned_count = len([m for m in engine.mentees.values() if m.assigned_mentor])
            st.metric("Assigned Mentees", assigned_count)
        
        # Quick actions
        st.subheader("Quick Actions")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.button("🧑‍🏫 Add Mentor", use_container_width=True, help="Use sidebar to navigate to Add Mentor page")
        
        with col2:
            st.button("🎓 Add Mentee", use_container_width=True, help="Use sidebar to navigate to Add Mentee page")
        
        with col3:
            st.button("🔄 Run Matching", use_container_width=True, help="Use sidebar to navigate to Matching page")
        
        # Recent activity
        if engine.match_history:
            st.subheader("Recent Matches")
            recent_matches = engine.match_history[-5:]
            
            for match in recent_matches:
                mentee = engine.mentees.get(match.mentee_id)
                mentor = engine.mentors.get(match.mentor_id)
                
                if mentee and mentor:
                    st.write(f"✅ {mentee.name} matched with {mentor.name} (Score: {match.score:.3f})")
    
    elif page == "Add Mentor":
        display_mentor_form()
    
    elif page == "Add Mentee":
        display_mentee_form()
    
    elif page == "View Mentors":
        st.header("Mentors")
        display_mentors_table()
    
    elif page == "View Mentees":
        st.header("Mentees")
        display_mentees_table()
    
    elif page == "Matching":
        st.header("Matching System")
        display_matching_interface()
    
    elif page == "Analytics":
        st.header("Analytics & Reports")
        display_analytics()

if __name__ == "__main__":
    main()
