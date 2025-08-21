import streamlit as st
import yaml
import os
from datetime import datetime
import json
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Jobs & Skills Matcher - Hackathon Demo",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .demo-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .info-box {
        background: #d1ecf1;
        color: #0c5460;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #bee5eb;
    }
</style>
""", unsafe_allow_html=True)

def load_config():
    """Load configuration files"""
    try:
        with open('src/jobs_and_skills_matcher/config/agents.yaml', 'r') as f:
            agents_config = yaml.safe_load(f)
        with open('src/jobs_and_skills_matcher/config/tasks.yaml', 'r') as f:
            tasks_config = yaml.safe_load(f)
        return agents_config, tasks_config
    except Exception as e:
        st.error(f"Error loading configuration: {e}")
        return None, None

def simulate_crew_execution(user_inputs):
    """Simulate the crew execution for demo purposes"""
    # This is a simulation - in real implementation, you'd call the actual crew
    results = {
        "jobs_skills_matcher": {
            "role": "Jobs & Skills Matcher",
            "output": f"Based on your background in {user_inputs['education']} and interests in {user_inputs['interests']}, here are 5 relevant job opportunities in Nigeria:",
            "jobs": [
                "Data Entry Specialist - Remote/Office",
                "Customer Service Representative",
                "Content Writer/Editor",
                "Social Media Manager",
                "Administrative Assistant"
            ]
        },
        "training_recommender": {
            "role": "Training Recommender",
            "output": "Here are affordable training programs to boost your skills:",
            "programs": [
                "ALX Software Engineering Program (Free)",
                "Coursera Data Science Specialization",
                "Data Science Nigeria Bootcamp",
                "Wokkah Digital Skills Training",
                "Local Polytechnic Certificate Programs"
            ]
        },
        "career_path_advisor": {
            "role": "Career Path Advisor",
            "output": "Your career progression roadmap:",
            "roadmap": [
                "Entry Level (0-2 years): Administrative/Support roles",
                "Mid Level (2-5 years): Team Lead/Specialist positions",
                "Senior Level (5+ years): Manager/Director roles",
                "Long Term: Entrepreneurship or Executive positions"
            ]
        }
    }
    return results

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🚀 Jobs & Skills Matcher</h1>
        <h3>AI-Powered Career Guidance for Nigerian Youth</h3>
        <p>Connecting skills to opportunities, one career at a time</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("🎯 Demo Navigation")
    page = st.sidebar.selectbox(
        "Choose a section:",
        ["🏠 Home", "🔍 Live Demo", "🤖 AI Agents", "📊 Features", "💡 How It Works", "📈 Impact & Vision"]
    )
    
    if page == "🏠 Home":
        show_home_page()
    elif page == "🔍 Live Demo":
        show_live_demo()
    elif page == "🤖 AI Agents":
        show_ai_agents()
    elif page == "📊 Features":
        show_features()
    elif page == "💡 How It Works":
        show_how_it_works()
    elif page == "📈 Impact & Vision":
        show_impact_vision()

def show_home_page():
    st.markdown("""
    ## 🌟 Welcome to Jobs & Skills Matcher
    
    **The Problem:** Many Nigerian youths graduate but struggle to find jobs because they don't know which skills are in demand or how to start their career journey.
    
    **Our Solution:** An AI-driven career assistant that matches user skills and interests to job opportunities, suggests affordable training programs, and creates personalized career roadmaps.
    """)
    
    # Key Statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Youth Unemployment", "42.5%", "Nigeria")
    
    with col2:
        st.metric("Skills Gap", "60%", "Employers report")
    
    with col3:
        st.metric("Training Programs", "100+", "Free & Affordable")
    
    # Problem-Solution Visualization
    st.markdown("### 📊 The Challenge & Our Approach")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **❌ Current Challenges:**
        - Limited career guidance
        - Unclear skill requirements
        - Expensive training programs
        - No clear career roadmap
        - Information overload
        """)
    
    with col2:
        st.markdown("""
        **✅ Our Solution:**
        - AI-powered career matching
        - Personalized skill assessment
        - Free/affordable training recommendations
        - Clear career progression paths
        - Nigerian market focus
        """)

def show_live_demo():
    st.markdown("## 🔍 Live Demo - Experience the Magic!")
    
    st.info("🎯 **Demo Instructions:** Fill out the form below to see how our AI agents work together to create your personalized career roadmap!")
    
    # Demo Form
    with st.form("demo_form"):
        st.markdown("### 📝 Tell Us About Yourself")
        
        col1, col2 = st.columns(2)
        
        with col1:
            education = st.selectbox(
                "Education Level",
                ["High School", "Diploma", "Bachelor's Degree", "Master's Degree", "PhD", "Self-taught"]
            )
            
            age_group = st.selectbox(
                "Age Group",
                ["18-25", "26-35", "36-45", "45+"]
            )
        
        with col2:
            location = st.selectbox(
                "Location in Nigeria",
                ["Lagos", "Abuja", "Kano", "Ibadan", "Port Harcourt", "Other"]
            )
            
            experience = st.selectbox(
                "Work Experience",
                ["No experience", "1-2 years", "3-5 years", "5+ years"]
            )
        
        interests = st.multiselect(
            "Areas of Interest",
            ["Technology", "Business", "Healthcare", "Education", "Agriculture", "Creative Arts", "Finance", "Marketing", "Engineering", "Design"]
        )
        
        skills = st.multiselect(
            "Current Skills",
            ["Communication", "Problem Solving", "Microsoft Office", "Social Media", "Basic Programming", "Data Analysis", "Project Management", "Customer Service", "Writing", "Research"]
        )
        
        submit_button = st.form_submit_button("🚀 Generate My Career Roadmap!")
    
    if submit_button:
        if not interests or not skills:
            st.error("Please select at least one interest and skill area!")
            return
        
        # Show loading animation
        with st.spinner("🤖 Our AI agents are working together to create your personalized career roadmap..."):
            # Simulate processing time
            import time
            time.sleep(2)
        
        # Generate results
        user_inputs = {
            "education": education,
            "age_group": age_group,
            "location": location,
            "experience": experience,
            "interests": interests,
            "skills": skills
        }
        
        results = simulate_crew_execution(user_inputs)
        
        # Display results
        st.success("🎉 Your personalized career roadmap is ready!")
        
        # Jobs & Skills Matcher Results
        st.markdown("### 💼 Job Opportunities")
        st.markdown(f"**{results['jobs_skills_matcher']['output']}**")
        
        for i, job in enumerate(results['jobs_skills_matcher']['jobs'], 1):
            st.markdown(f"{i}. **{job}**")
        
        # Training Recommendations
        st.markdown("### 📚 Training Programs")
        st.markdown(f"**{results['training_recommender']['output']}**")
        
        for i, program in enumerate(results['training_recommender']['programs'], 1):
            st.markdown(f"{i}. **{program}**")
        
        # Career Roadmap
        st.markdown("### 🗺️ Career Progression Roadmap")
        st.markdown(f"**{results['career_path_advisor']['output']}**")
        
        for i, step in enumerate(results['career_path_advisor']['roadmap'], 1):
            st.markdown(f"{i}. **{step}**")
        
        # Download option
        st.markdown("### 📥 Download Your Roadmap")
        roadmap_text = f"""
# Personal Career Roadmap
Generated on: {datetime.now().strftime('%B %d, %Y')}

## Your Profile
- Education: {education}
- Age Group: {age_group}
- Location: {location}
- Experience: {experience}
- Interests: {', '.join(interests)}
- Skills: {', '.join(skills)}

## Job Opportunities
{chr(10).join([f"{i}. {job}" for i, job in enumerate(results['jobs_skills_matcher']['jobs'], 1)])}

## Training Programs
{chr(10).join([f"{i}. {program}" for i, program in enumerate(results['training_recommender']['programs'], 1)])}

## Career Roadmap
{chr(10).join([f"{i}. {step}" for i, step in enumerate(results['career_path_advisor']['roadmap'], 1)])}
        """
        
        st.download_button(
            label="📄 Download as Markdown",
            data=roadmap_text,
            file_name=f"career_roadmap_{datetime.now().strftime('%Y%m%d')}.md",
            mime="text/markdown"
        )

def show_ai_agents():
    st.markdown("## 🤖 Meet Our AI Agents")
    
    agents_config, _ = load_config()
    
    if agents_config:
        for agent_name, agent_config in agents_config.items():
            with st.expander(f"🔹 {agent_config['role']}", expanded=True):
                st.markdown(f"**Goal:** {agent_config['goal']}")
                st.markdown(f"**Backstory:** {agent_config['backstory']}")
                
                # Agent capabilities visualization
                if agent_name == "jobs_skills_matcher":
                    st.markdown("**Capabilities:**")
                    st.markdown("- Skill assessment and analysis")
                    st.markdown("- Job market research")
                    st.markdown("- Role suitability matching")
                    st.markdown("- Nigerian market insights")
                
                elif agent_name == "training_recommender":
                    st.markdown("**Capabilities:**")
                    st.markdown("- Training program research")
                    st.markdown("- Cost-benefit analysis")
                    st.markdown("- Skill gap identification")
                    st.markdown("- Local program knowledge")
                
                elif agent_name == "career_path_advisor":
                    st.markdown("**Capabilities:**")
                    st.markdown("- Career progression planning")
                    st.markdown("- Long-term goal setting")
                    st.markdown("- Industry trend analysis")
                    st.markdown("- Growth strategy development")
                
                elif agent_name == "jobs_aggregator":
                    st.markdown("**Capabilities:**")
                    st.markdown("- Report compilation")
                    st.markdown("- Data synthesis")
                    st.markdown("- Actionable insights creation")
                    st.markdown("- Personalized recommendations")
    else:
        st.error("Unable to load agent configurations")

def show_features():
    st.markdown("## 📊 Key Features")
    
    features = [
        {
            "title": "🎯 Smart Skill Matching",
            "description": "AI-powered analysis of your skills and interests to find the perfect job matches",
            "icon": "🎯"
        },
        {
            "title": "📚 Training Recommendations",
            "description": "Curated list of free and affordable training programs from trusted providers",
            "icon": "📚"
        },
        {
            "title": "🗺️ Career Roadmap",
            "description": "Personalized step-by-step career progression plan with clear milestones",
            "icon": "🗺️"
        },
        {
            "title": "🇳🇬 Nigerian Market Focus",
            "description": "Tailored specifically for the Nigerian job market and local opportunities",
            "icon": "🇳🇬"
        },
        {
            "title": "🤖 Multi-Agent AI System",
            "description": "Specialized AI agents working together for comprehensive career guidance",
            "icon": "🤖"
        },
        {
            "title": "💡 Actionable Insights",
            "description": "Practical, implementable advice with clear next steps",
            "icon": "💡"
        }
    ]
    
    # Display features in a grid
    cols = st.columns(2)
    for i, feature in enumerate(features):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="feature-card">
                <h4>{feature['icon']} {feature['title']}</h4>
                <p>{feature['description']}</p>
            </div>
            """, unsafe_allow_html=True)

def show_how_it_works():
    st.markdown("## 💡 How It Works")
    
    st.markdown("""
    Our system uses a sophisticated multi-agent AI architecture to provide comprehensive career guidance:
    """)
    
    # Step-by-step process
    steps = [
        {
            "step": 1,
            "title": "User Input & Analysis",
            "description": "You provide your background, skills, and interests through our intuitive interface",
            "icon": "📝"
        },
        {
            "step": 2,
            "title": "AI Agent Collaboration",
            "description": "Our specialized AI agents work together to analyze your profile and market opportunities",
            "icon": "🤝"
        },
        {
            "step": 3,
            "title": "Job Matching",
            "description": "The Jobs & Skills Matcher identifies relevant opportunities in the Nigerian market",
            "icon": "💼"
        },
        {
            "step": 4,
            "title": "Training Recommendations",
            "description": "The Training Recommender suggests affordable programs to develop required skills",
            "icon": "📚"
        },
        {
            "step": 5,
            "title": "Career Planning",
            "description": "The Career Path Advisor creates a long-term progression roadmap",
            "icon": "🗺️"
        },
        {
            "step": 6,
            "title": "Report Generation",
            "description": "All insights are compiled into a comprehensive, actionable career roadmap",
            "icon": "📊"
        }
    ]
    
    for step in steps:
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown(f"<h2>{step['icon']}</h2>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"**Step {step['step']}: {step['title']}**")
            st.markdown(step['description'])
        st.divider()

def show_impact_vision():
    st.markdown("## 📈 Impact & Vision")
    
    # Impact metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Immediate Impact")
        st.markdown("- Reduce career confusion by 70%")
        st.markdown("- Connect youth to relevant opportunities")
        st.markdown("- Provide clear career direction")
        st.markdown("- Increase employability awareness")
    
    with col2:
        st.markdown("### 🚀 Long-term Vision")
        st.markdown("- Scale across all Nigerian states")
        st.markdown("- Partner with educational institutions")
        st.markdown("- Integrate with job platforms")
        st.markdown("- Create a comprehensive career ecosystem")
    
    # Market opportunity
    st.markdown("### 💼 Market Opportunity")
    st.markdown("""
    - **Target Market:** 40+ million Nigerian youths
    - **Market Size:** $2.5 billion career services market
    - **Growth Potential:** 25% annual growth rate
    - **Competitive Advantage:** AI-powered, Nigerian-focused, comprehensive approach
    """)
    
    # Social impact
    st.markdown("### 🌍 Social Impact")
    st.markdown("""
    - **Youth Empowerment:** Help young Nigerians build meaningful careers
    - **Economic Development:** Reduce unemployment and boost productivity
    - **Skill Development:** Bridge the gap between education and employment
    - **Community Building:** Create a network of career-focused individuals
    """)

if __name__ == "__main__":
    main()
