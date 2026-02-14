"""
Personal Career Navigator - Streamlit App
Main application interface
"""

import streamlit as st
import json
from agents.skills_extractor import extract_skills_from_text
from agents.role_analyzer import get_dream_role_requirements, get_all_available_roles
from agents.gap_analyzer import analyze_skill_gaps, get_quick_wins
from agents.roadmap_generator import generate_30day_plan, simulate_adaptation
from utils.visualizations import create_skill_gap_chart, create_learning_tree_mermaid, format_day_card
from utils.pdf_parser import extract_text_from_pdf, validate_pdf_file

# Page configuration
st.set_page_config(
    page_title="Personal Career Navigator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stProgress > div > div > div > div {
        background-color: #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🚀 Personal Career Navigator</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Your AI Career Co-Pilot - Not a Chatbot, An Agent</p>', unsafe_allow_html=True)

# Initialize session state
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False

# Sidebar - User Input
with st.sidebar:
    st.header("📝 Your Profile")
    
    # Add tabs for different input methods
    input_method = st.radio(
        "Choose input method:",
        ["📄 Upload PDF Resume", "✍️ Paste Text"],
        index=0
    )
    
    resume_text = ""
    
    if input_method == "📄 Upload PDF Resume":
        st.markdown("### Upload Your Resume")
        
        uploaded_file = st.file_uploader(
            "Choose a PDF file (Max 10MB)",
            type=['pdf'],
            help="Upload your resume in PDF format. Max size: 10MB"
        )
        
        if uploaded_file is not None:
            # Validate file
            from utils.pdf_parser import validate_pdf_file, extract_text_from_pdf
            
            is_valid, error_message = validate_pdf_file(uploaded_file, max_size_mb=10)
            
            if is_valid:
                # Show file info
                file_size_mb = uploaded_file.size / (1024 * 1024)
                st.success(f"✅ File uploaded: {uploaded_file.name} ({file_size_mb:.2f} MB)")
                
                # Extract text from PDF
                with st.spinner("📖 Reading your resume..."):
                    resume_text = extract_text_from_pdf(uploaded_file)
                
                if resume_text.strip():
                    st.success(f"✅ Extracted {len(resume_text)} characters from PDF")
                    
                    # Show preview
                    with st.expander("👀 Preview extracted text"):
                        st.text_area("Resume content:", resume_text[:500] + "...", height=200, disabled=True)
                else:
                    st.error("❌ Could not extract text from PDF. Please try a different file or use the 'Paste Text' option.")
            else:
                st.error(f"❌ {error_message}")
    
    else:  # Paste Text option
        st.markdown("### Paste Your Resume")
        resume_text = st.text_area(
            "Paste your resume, LinkedIn summary, or describe your skills:",
            height=250,
            placeholder="Example:\n\nI'm a software developer with 2 years of experience in Python and JavaScript. I've built web applications using React and Flask. I have a bachelor's degree in Computer Science. My projects include an e-commerce website and a machine learning model for sentiment analysis..."
        )
    
    # Dream role selection
    st.markdown("---")
    available_roles = get_all_available_roles()
    dream_role = st.selectbox(
        "🎯 Dream Role:",
        available_roles,
        index=0
    )
    
    st.markdown("---")
    
    # Analyze button
    analyze_button = st.button("🔍 Analyze & Generate Plan", type="primary", use_container_width=True)
    
    if analyze_button:
        if not resume_text.strip():
            st.error("⚠️ Please upload a PDF resume or paste your profile information!")
        else:
            with st.spinner("🤖 Agent is analyzing your profile..."):
                # Progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Step 1: Extract skills
                status_text.text("Step 1/4: Extracting skills from your profile...")
                progress_bar.progress(25)
                skills_data = extract_skills_from_text(resume_text)
                st.session_state['skills'] = skills_data
                
                # Step 2: Analyze role requirements
                status_text.text("Step 2/4: Analyzing dream role requirements...")
                progress_bar.progress(50)
                role_requirements = get_dream_role_requirements(dream_role)
                st.session_state['role_req'] = role_requirements
                st.session_state['dream_role'] = dream_role
                
                # Step 3: Gap analysis (CORE REASONING)
                status_text.text("Step 3/4: Performing multi-step gap analysis...")
                progress_bar.progress(75)
                gap_analysis = analyze_skill_gaps(skills_data, role_requirements)
                st.session_state['gaps'] = gap_analysis
                
                # Step 4: Generate roadmap
                status_text.text("Step 4/4: Generating your personalized 30-day roadmap...")
                progress_bar.progress(90)
                roadmap = generate_30day_plan(gap_analysis, skills_data)
                st.session_state['roadmap'] = roadmap
                
                progress_bar.progress(100)
                status_text.text("✅ Analysis complete!")
                
                st.session_state.analysis_complete = True
                st.success("✨ Analysis complete! Check the tabs below.")

# Main content area
if st.session_state.analysis_complete:
    
    # Create tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Skills Overview",
        "🎯 Gap Analysis",
        "📅 30-Day Roadmap",
        "🌳 Learning Tree",
        "🧠 Agent Reasoning"
    ])
    
    # Tab 1: Skills Overview
    with tab1:
        st.header("Your Current Skills Profile")
        
        skills = st.session_state['skills']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💻 Technical Skills")
            tech_skills = skills.get('technical_skills', [])
            if tech_skills:
                for skill in tech_skills:
                    st.markdown(f"✓ {skill}")
            else:
                st.info("No technical skills found in your profile.")
        
        with col2:
            st.subheader("🤝 Soft Skills")
            soft_skills = skills.get('non_technical_skills', [])
            if soft_skills:
                for skill in soft_skills:
                    st.markdown(f"✓ {skill}")
            else:
                st.info("No soft skills explicitly mentioned.")
        
        st.markdown("---")
        
        # Experience & Education
        col3, col4 = st.columns(2)
        
        with col3:
            st.subheader("📈 Experience")
            exp_years = skills.get('experience_years', 0)
            exp_level = skills.get('experience_level', 'Unknown')
            st.metric("Years of Experience", exp_years)
            st.info(f"Level: **{exp_level}**")
        
        with col4:
            st.subheader("🎓 Education")
            education = skills.get('education', [])
            if education:
                for edu in education:
                    st.markdown(f"• {edu}")
            else:
                st.info("No education information found.")
        
        st.markdown("---")
        
        # Projects
        st.subheader("🚀 Projects")
        projects = skills.get('projects', [])
        if projects:
            for idx, project in enumerate(projects, 1):
                project_name = project.get('name', 'Unnamed Project')
                project_desc = project.get('description', '')
                
                # Display full project name and description
                st.markdown(f"**{idx}. {project_name}**")
                
                # If there's a description, show it below
                if project_desc and project_desc != project_name:
                    st.caption(project_desc)
                
                st.write("")  # Add spacing between projects
        else:
            st.info("No projects found in your profile.")
    
    # Tab 2: Gap Analysis
    with tab2:
        st.header(f"Skill Gap Analysis for {st.session_state.get('dream_role', 'Target Role')}")
        
        gaps = st.session_state['gaps']
        role_req = st.session_state['role_req']
        
        # Readiness score
        readiness = gaps.get('readiness_score', 0)
        st.metric(
            "🎯 Role Readiness Score",
            f"{readiness}%",
            delta=f"{readiness - 50}% vs average candidate"
        )
        
        st.progress(readiness / 100)
        
        if readiness >= 80:
            st.success("🎉 You're highly qualified! Focus on the nice-to-have skills to stand out.")
        elif readiness >= 50:
            st.warning("⚡ You're on the right track! Address the critical gaps to become job-ready.")
        else:
            st.info("💪 You have work to do, but this roadmap will get you there!")
        
        st.markdown("---")
        
        # Gap visualization
        st.markdown(create_skill_gap_chart(gaps))
        
        st.markdown("---")
        
        # Critical Gaps
        st.subheader("🔴 Critical Skills to Learn")
        critical_gaps = gaps.get('critical_gaps', [])
        
        if critical_gaps:
            for gap in critical_gaps:
                with st.expander(f"🔴 {gap.get('skill', 'Unknown Skill')} - {gap.get('estimated_learning_days', '?')} days"):
                    st.write(f"**Why it matters:** {gap.get('reasoning', 'Important for the role.')}")
                    st.write(f"**Career Impact:** {gap.get('career_impact', 'N/A')}/10")
                    st.write(f"**Salary Impact:** {gap.get('salary_impact', 'Unknown')}")
                    
                    prereqs = gap.get('prerequisites', [])
                    if prereqs:
                        st.write(f"**Prerequisites:** {', '.join(prereqs)}")
        else:
            st.success("No critical gaps! You meet all core requirements.")
        
        st.markdown("---")
        
        # Important Gaps
        st.subheader("🟡 Important Skills to Learn")
        important_gaps = gaps.get('important_gaps', [])
        
        if important_gaps:
            for gap in important_gaps[:5]:  # Top 5
                with st.expander(f"🟡 {gap.get('skill', 'Unknown Skill')} - {gap.get('estimated_learning_days', '?')} days"):
                    st.write(f"**Reasoning:** {gap.get('reasoning', 'Helpful for the role.')}")
        else:
            st.info("No important gaps identified.")
        
        st.markdown("---")
        
        # Strengths
        st.subheader("✅ Your Strengths")
        strengths = gaps.get('strengths', [])
        if strengths:
            cols = st.columns(3)
            for idx, strength in enumerate(strengths):
                with cols[idx % 3]:
                    st.success(f"✓ {strength}")
        else:
            st.info("Build on your skills to develop strengths!")
        
        st.markdown("---")
        
        # Quick Wins
        st.subheader("⚡ Quick Wins - High Impact, Low Effort")
        quick_wins = get_quick_wins(gaps)
        
        if quick_wins:
            st.write("These skills can be learned quickly and will make a big difference:")
            for win in quick_wins:
                st.info(f"**{win.get('skill')}** - {win.get('estimated_learning_days')} days (Impact: {win.get('career_impact')}/10)")
        else:
            st.info("No quick wins identified. Focus on the critical gaps.")
    
    # Tab 3: 30-Day Roadmap
    with tab3:
        st.header("📅 Your Personalized 30-Day Learning Roadmap")
        
        roadmap = st.session_state['roadmap']
        
        # Roadmap overview
        st.subheader(roadmap.get('roadmap_title', '30-Day Learning Path'))
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Days", roadmap.get('total_days', 30))
        with col2:
            st.metric("Hours/Day", roadmap.get('estimated_hours_per_day', 6))
        with col3:
            total_hours = roadmap.get('total_days', 30) * roadmap.get('estimated_hours_per_day', 6)
            st.metric("Total Hours", total_hours)
        
        st.markdown("---")
        
        # Day-by-day breakdown
        st.subheader("📖 Daily Breakdown")
        
        days = roadmap.get('days', [])
        
        # Week filter
        week_filter = st.selectbox("Filter by Week:", ["All Weeks", "Week 1 (Days 1-7)", "Week 2 (Days 8-14)", "Week 3 (Days 15-21)", "Week 4 (Days 22-30)"])
        
        if week_filter == "Week 1 (Days 1-7)":
            days_to_show = [d for d in days if 1 <= d.get('day_number', 0) <= 7]
        elif week_filter == "Week 2 (Days 8-14)":
            days_to_show = [d for d in days if 8 <= d.get('day_number', 0) <= 14]
        elif week_filter == "Week 3 (Days 15-21)":
            days_to_show = [d for d in days if 15 <= d.get('day_number', 0) <= 21]
        elif week_filter == "Week 4 (Days 22-30)":
            days_to_show = [d for d in days if 22 <= d.get('day_number', 0) <= 30]
        else:
            days_to_show = days
        
        for day in days_to_show:
            day_num = day.get('day_number', '?')
            skill = day.get('focus_skill', 'Unknown')
            goal = day.get('learning_goal', '')
            
            with st.expander(f"Day {day_num}: {skill}", expanded=(day_num <= 3)):
                st.markdown(f"**Learning Goal:** {goal}")
                
                # Morning session
                morning = day.get('morning_session', {})
                if morning:
                    st.markdown("#### ☀️ Morning Session (Theory)")
                    st.write(f"**Activity:** {morning.get('activity', 'Study')}")
                    
                    resources = morning.get('resources', [])
                    if resources:
                        st.write("**Resources:**")
                        for resource in resources:
                            st.markdown(f"- {resource}")
                    
                    curated = morning.get('curated_courses', [])
                    if curated:
                        st.write("**Recommended Courses:**")
                        for course in curated:
                            st.markdown(f"- {course}")
                
                # Afternoon session
                afternoon = day.get('afternoon_session', {})
                if afternoon:
                    st.markdown("#### 🌤️ Afternoon Session (Practice)")
                    st.write(f"**Activity:** {afternoon.get('activity', 'Build')}")
                    
                    project_ideas = afternoon.get('project_ideas', [])
                    if project_ideas:
                        st.write("**Project Ideas:**")
                        for project in project_ideas:
                            st.markdown(f"- {project}")
                
                # Checkpoint
                checkpoint = day.get('checkpoint', '')
                if checkpoint:
                    st.markdown("#### ✅ Checkpoint")
                    st.info(checkpoint)
                
                # Deliverable
                deliverable = day.get('deliverable', '')
                if deliverable:
                    st.markdown("#### 🎯 Deliverable")
                    st.success(deliverable)
                
                # Documentation link
                doc_link = day.get('documentation_link', '')
                if doc_link:
                    st.markdown(f"[📚 Official Documentation]({doc_link})")
        
        st.markdown("---")
        
        # Projects section
        st.subheader("🚀 Milestone Projects")
        projects = roadmap.get('projects', [])
        
        if projects:
            for project in projects:
                day = project.get('day', '?')
                name = project.get('name', 'Unnamed Project')
                desc = project.get('description', '')
                skills = project.get('skills_applied', [])
                
                with st.expander(f"Day {day}: {name}"):
                    st.write(desc)
                    if skills:
                        st.write(f"**Skills Applied:** {', '.join(skills)}")
        else:
            st.info("No specific milestone projects defined in this roadmap.")
        
        st.markdown("---")
        
        # Adaptation rules
        st.subheader("🔄 How This Roadmap Adapts")
        adaptation_rules = roadmap.get('adaptation_rules', [])
        
        if adaptation_rules:
            for rule in adaptation_rules:
                st.markdown(f"• {rule}")
        else:
            st.info("""
            This roadmap adapts based on your progress:
            - Complete a day early → Move to the next skill
            - Struggling with a concept → Add 1-2 extra days for that skill
            - Mark milestones complete → Unlock advanced challenges
            """)
    
    # Tab 4: Learning Tree Visualization
    with tab4:
        st.header("🌳 Your Learning Journey Visualized")
        
        roadmap = st.session_state['roadmap']
        
        # Mermaid diagram
        st.subheader("Learning Path Flow")
        mermaid_code = create_learning_tree_mermaid(roadmap)
        
        st.code(mermaid_code, language="mermaid")
        
        st.info("Copy the code above and paste it into https://mermaid.live/ to see the interactive diagram!")
        
        st.markdown("---")
        
        # Timeline view
        st.subheader("📆 Timeline View")
        
        days = roadmap.get('days', [])
        if days:
            # Group by weeks
            weeks = {
                "Week 1": [d for d in days if 1 <= d.get('day_number', 0) <= 7],
                "Week 2": [d for d in days if 8 <= d.get('day_number', 0) <= 14],
                "Week 3": [d for d in days if 15 <= d.get('day_number', 0) <= 21],
                "Week 4": [d for d in days if 22 <= d.get('day_number', 0) <= 30]
            }
            
            for week_name, week_days in weeks.items():
                if week_days:
                    st.markdown(f"### {week_name}")
                    skills_this_week = [d.get('focus_skill', 'Unknown') for d in week_days]
                    st.write(f"**Focus Areas:** {', '.join(set(skills_this_week))}")
                    
                    # Fix: Ensure progress value is between 0 and 1
                    progress_value = min(len(week_days) / 7.0, 1.0)
                    st.progress(progress_value)
                    
                    # Show day count
                    st.caption(f"{len(week_days)} days planned for this week")
                    st.markdown("---")
        else:
            st.info("No timeline data available.")
        
        st.markdown("---")
        
        # Simulation of adaptation
        st.subheader("🎮 Adaptive Learning Simulation")
        st.write("See how the roadmap adapts if you complete days ahead of schedule:")
        
        if st.button("Simulate: Complete Day 5 Early"):
            with st.spinner("Agent is re-planning your roadmap..."):
                adapted_roadmap = simulate_adaptation(roadmap, [5])
                
                if 'adaptation_note' in adapted_roadmap:
                    st.success(adapted_roadmap['adaptation_note'])
                else:
                    st.info("Roadmap adjusted to account for faster progress!")
    
    # Tab 5: Agent Reasoning
    with tab5:
        st.header("🧠 How the Agent Analyzed Your Profile")
        
        st.write("""
        This tab shows the **multi-step reasoning** the agent used to create your personalized plan.
        This is what makes it **agentic** - not just a chatbot response.
        """)
        
        st.markdown("---")
        
        # Step 1
        st.subheader("Step 1: Skills Extraction")
        st.write("""
        The agent parsed your resume and extracted:
        - Technical skills
        - Soft skills
        - Projects
        - Experience level
        """)
        
        with st.expander("View Extracted Data"):
            st.json(st.session_state['skills'])
        
        st.markdown("---")
        
        # Step 2
        st.subheader("Step 2: Role Requirements Analysis")
        st.write(f"""
        The agent analyzed the **{st.session_state.get('dream_role')}** role and identified:
        - Required technical skills
        - Required soft skills
        - Nice-to-have skills
        - Market context (demand, salary)
        """)
        
        with st.expander("View Role Requirements"):
            st.json(st.session_state['role_req'])
        
        st.markdown("---")
        
        # Step 3
        st.subheader("Step 3: Multi-Step Gap Analysis (CORE REASONING)")
        st.write("""
        The agent performed **autonomous multi-step reasoning**:
        
        1. **Compared** your skills vs role requirements
        2. **Categorized** gaps by priority (Critical/Important/Nice-to-have)
        3. **Estimated** learning time for each skill
        4. **Identified** prerequisite dependencies
        5. **Calculated** career impact and salary impact
        6. **Generated** optimal learning sequence
        
        This is NOT a single LLM call - it's true agentic reasoning.
        """)
        
        with st.expander("View Gap Analysis Details"):
            st.json(st.session_state['gaps'])
        
        st.markdown("---")
        
        # Step 4
        st.subheader("Step 4: Personalized Roadmap Generation")
        st.write("""
        Based on the gap analysis, the agent:
        - Created a day-by-day learning plan
        - Balanced theory (40%) and practice (60%)
        - Curated real resources (courses, projects, docs)
        - Set checkpoints to verify learning
        - Designed milestone projects
        - Built in adaptation rules
        """)
        
        with st.expander("View Full Roadmap JSON"):
            st.json(st.session_state['roadmap'])
        
        st.markdown("---")
        
        # Why this is agentic
        st.subheader("🤖 Why This Is Agentic (Not a Chatbot)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### ❌ Traditional Chatbot")
            st.code("""
User: "Help me become an AI engineer"

Bot: "Here are some skills:
- Python
- Machine Learning
- Deep Learning
[Generic advice, no analysis]
            """)
        
        with col2:
            st.markdown("### ✅ Our Agentic System")
            st.code("""
Agent 1: *Extracts your skills*
Agent 2: *Analyzes job market*
Agent 3: *Multi-step reasoning*
  - Compares skills
  - Prioritizes gaps
  - Builds dependency tree
Agent 4: *Creates adaptive plan*
  - Day-by-day roadmap
  - Real resources
  - Progress checkpoints
  - Adaptation rules
            """)
        
        st.info("""
        **Key Agentic Properties:**
        1. **Autonomy**: Makes decisions without constant human input
        2. **Goal-Oriented**: Clear objective (make you job-ready)
        3. **Multi-Step Reasoning**: Chains analysis → planning
        4. **Adaptive**: Changes based on your progress
        5. **Proactive**: Suggests next steps
        """)

else:
    # Welcome screen
    st.info("""
    👈 **Get Started**: Upload your resume or paste your profile in the sidebar and click "Analyze & Generate Plan"
    
    **What this agent does:**
    - 📊 Analyzes your skills from resume/profile
    - 🎯 Compares against your dream role requirements
    - 🧠 Performs multi-step reasoning to find gaps
    - 📅 Generates a personalized 30-day learning roadmap
    - 🔄 Adapts based on your progress
    
    **This is NOT a chatbot - it's an autonomous career co-pilot!**
    """)
    
    # Instructions
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📄 Option 1: Upload PDF Resume")
        st.markdown("""
        1. Click "Upload PDF Resume" in sidebar
        2. Choose your resume PDF (max 10MB)
        3. Wait for text extraction
        4. Select your dream role
        5. Click "Analyze & Generate Plan"
        """)
        
        st.info("✅ **Supports**: Standard resume PDFs with text (not scanned images)")
    
    with col2:
        st.markdown("### ✍️ Option 2: Paste Text")
        st.markdown("""
        1. Click "Paste Text" in sidebar
        2. Copy-paste your resume or LinkedIn profile
        3. Select your dream role
        4. Click "Analyze & Generate Plan"
        """)
        
        st.info("✅ **Best for**: Quick testing or if PDF upload fails")
    
    # Sample resume for testing
    st.markdown("---")
    with st.expander("💡 Need a sample resume to test? (Copy & Paste)"):
        st.code("""
I'm a software developer with 2 years of experience. I work primarily with JavaScript and have built several web applications using React and Node.js. 

I have a Bachelor's degree in Computer Science from State University. 

My main projects include:
- An e-commerce website with React frontend and Express backend
- A task management app with real-time updates using Socket.io
- A weather dashboard that fetches data from external APIs

I'm comfortable with Git, have basic knowledge of SQL, and have deployed apps on Heroku. I'm interested in transitioning into AI engineering and have completed an online course on machine learning fundamentals.

Skills: JavaScript, React, Node.js, Express, HTML/CSS, Git, SQL, Basic Python
        """, language="text")
        st.info("👆 Copy this and use the 'Paste Text' option to see the agent in action!")
    
    # Feature highlights
    st.markdown("---")
    st.markdown("### ✨ Key Features")
    
    feat_col1, feat_col2, feat_col3 = st.columns(3)
    
    with feat_col1:
        st.markdown("#### 🧠 AI-Powered Analysis")
        st.write("Multi-step reasoning to identify your exact skill gaps")
    
    with feat_col2:
        st.markdown("#### 📅 30-Day Roadmap")
        st.write("Day-by-day learning plan with real resources")
    
    with feat_col3:
        st.markdown("#### 🔄 Adaptive Planning")
        st.write("Roadmap adjusts based on your progress")