"""
Demo Data for Jobs & Skills Matcher Hackathon Presentation
This file contains sample user profiles for consistent demo results
"""

# Sample user profiles for demo purposes
DEMO_USERS = {
    "fresh_graduate": {
        "name": "Sarah Adebayo",
        "education": "Bachelor's Degree",
        "age_group": "18-25",
        "location": "Lagos",
        "experience": "No experience",
        "interests": ["Technology", "Business"],
        "skills": ["Communication", "Problem Solving", "Microsoft Office"],
        "background": "Recent graduate in Business Administration from University of Lagos"
    },
    
    "career_changer": {
        "name": "Michael Okonkwo",
        "education": "Bachelor's Degree",
        "age_group": "26-35",
        "location": "Abuja",
        "experience": "3-5 years",
        "interests": ["Technology", "Finance", "Marketing"],
        "skills": ["Project Management", "Customer Service", "Data Analysis", "Writing"],
        "background": "Marketing professional looking to transition into tech"
    },
    
    "self_taught_developer": {
        "name": "Aisha Yusuf",
        "education": "Self-taught",
        "age_group": "18-25",
        "location": "Kano",
        "experience": "1-2 years",
        "interests": ["Technology", "Design", "Creative Arts"],
        "skills": ["Basic Programming", "Social Media", "Problem Solving", "Communication"],
        "background": "Self-taught programmer with basic web development skills"
    },
    
    "agriculture_student": {
        "name": "David Okechukwu",
        "education": "Diploma",
        "age_group": "18-25",
        "location": "Ibadan",
        "experience": "No experience",
        "interests": ["Agriculture", "Business", "Technology"],
        "skills": ["Research", "Problem Solving", "Microsoft Office", "Communication"],
        "background": "Agriculture diploma student interested in agribusiness"
    }
}

# Pre-generated demo results for consistent presentation
DEMO_RESULTS = {
    "fresh_graduate": {
        "jobs_skills_matcher": {
            "role": "Jobs & Skills Matcher",
            "output": "Based on your background in Business Administration and interests in Technology and Business, here are 5 relevant job opportunities in Nigeria:",
            "jobs": [
                "Business Development Associate - Tech Startups",
                "Customer Success Representative",
                "Administrative Assistant - Corporate Offices",
                "Sales Representative - B2B Companies",
                "Project Coordinator - Consulting Firms"
            ]
        },
        "training_recommender": {
            "role": "Training Recommender",
            "output": "Here are affordable training programs to boost your skills:",
            "programs": [
                "ALX Software Engineering Program (Free)",
                "Coursera Business Analytics Specialization",
                "Data Science Nigeria Bootcamp",
                "Wokkah Digital Marketing Training",
                "Local Polytechnic Business Certificate Programs"
            ]
        },
        "career_path_advisor": {
            "role": "Career Path Advisor",
            "output": "Your career progression roadmap:",
            "roadmap": [
                "Entry Level (0-2 years): Administrative/Business Support roles",
                "Mid Level (2-5 years): Business Analyst/Project Manager positions",
                "Senior Level (5+ years): Business Development Manager/Director",
                "Long Term: Entrepreneurship or Executive positions in tech companies"
            ]
        }
    },
    
    "career_changer": {
        "jobs_skills_matcher": {
            "role": "Jobs & Skills Matcher",
            "output": "Based on your marketing background and interest in technology, here are 5 relevant job opportunities in Nigeria:",
            "jobs": [
                "Digital Marketing Manager - Tech Companies",
                "Product Marketing Specialist",
                "Growth Marketing Manager",
                "Marketing Operations Analyst",
                "Customer Experience Manager"
            ]
        },
        "training_recommender": {
            "role": "Training Recommender",
            "output": "Here are affordable training programs to boost your tech skills:",
            "programs": [
                "Google Digital Marketing Certification (Free)",
                "Coursera Digital Marketing Specialization",
                "Data Science Nigeria Analytics Bootcamp",
                "Wokkah Advanced Digital Skills Training",
                "ALX Product Management Program"
            ]
        },
        "career_path_advisor": {
            "role": "Career Path Advisor",
            "output": "Your career progression roadmap:",
            "roadmap": [
                "Entry Level (0-1 year): Digital Marketing Specialist",
                "Mid Level (1-3 years): Senior Digital Marketing Manager",
                "Senior Level (3-5 years): Marketing Director/Head of Growth",
                "Long Term: VP Marketing or Chief Marketing Officer"
            ]
        }
    },
    
    "self_taught_developer": {
        "jobs_skills_matcher": {
            "role": "Jobs & Skills Matcher",
            "output": "Based on your programming skills and creative interests, here are 5 relevant job opportunities in Nigeria:",
            "jobs": [
                "Frontend Developer - Web Agencies",
                "UI/UX Designer - Tech Startups",
                "Web Developer - Freelance Platforms",
                "Digital Content Creator",
                "Social Media Manager - Tech Companies"
            ]
        },
        "training_recommender": {
            "role": "Training Recommender",
            "output": "Here are affordable training programs to advance your tech skills:",
            "programs": [
                "ALX Software Engineering Program (Free)",
                "Coursera Web Development Specialization",
                "Data Science Nigeria Full-Stack Bootcamp",
                "Wokkah Advanced Programming Training",
                "FreeCodeCamp Full-Stack Development (Free)"
            ]
        },
        "career_path_advisor": {
            "role": "Career Path Advisor",
            "output": "Your career progression roadmap:",
            "roadmap": [
                "Entry Level (0-2 years): Junior Developer/Designer roles",
                "Mid Level (2-4 years): Full-Stack Developer/Senior Designer",
                "Senior Level (4-6 years): Tech Lead/Design Lead",
                "Long Term: Engineering Manager or Creative Director"
            ]
        }
    },
    
    "agriculture_student": {
        "jobs_skills_matcher": {
            "role": "Jobs & Skills Matcher",
            "output": "Based on your agriculture background and business interests, here are 5 relevant job opportunities in Nigeria:",
            "jobs": [
                "Agricultural Extension Officer",
                "Agribusiness Development Officer",
                "Farm Manager - Commercial Farms",
                "Agricultural Sales Representative",
                "Research Assistant - Agricultural Institutes"
            ]
        },
        "training_recommender": {
            "role": "Training Recommender",
            "output": "Here are affordable training programs to boost your agribusiness skills:",
            "programs": [
                "Coursera Sustainable Agriculture Specialization",
                "Local Agricultural Extension Training Programs",
                "Wokkah Business Management Training",
                "Data Science Nigeria for Agriculture",
                "Polytechnic Agribusiness Certificate Programs"
            ]
        },
        "career_path_advisor": {
            "role": "Career Path Advisor",
            "output": "Your career progression roadmap:",
            "roadmap": [
                "Entry Level (0-2 years): Agricultural Extension Officer",
                "Mid Level (2-5 years): Agribusiness Manager",
                "Senior Level (5+ years): Agricultural Project Director",
                "Long Term: Agricultural Entrepreneur or Policy Advisor"
            ]
        }
    }
}

def get_demo_user(profile_type="fresh_graduate"):
    """Get a demo user profile"""
    return DEMO_USERS.get(profile_type, DEMO_USERS["fresh_graduate"])

def get_demo_results(profile_type="fresh_graduate"):
    """Get pre-generated demo results"""
    return DEMO_RESULTS.get(profile_type, DEMO_RESULTS["fresh_graduate"])

def list_demo_profiles():
    """List available demo profiles"""
    return list(DEMO_USERS.keys())

def get_demo_summary():
    """Get a summary of all demo profiles"""
    summary = "Available Demo Profiles:\n"
    summary += "=" * 30 + "\n"
    
    for profile_type, profile in DEMO_USERS.items():
        summary += f"\n{profile_type.replace('_', ' ').title()}:\n"
        summary += f"  Name: {profile['name']}\n"
        summary += f"  Background: {profile['background']}\n"
        summary += f"  Interests: {', '.join(profile['interests'])}\n"
        summary += f"  Skills: {', '.join(profile['skills'])}\n"
    
    return summary

if __name__ == "__main__":
    print("🎯 Jobs & Skills Matcher - Demo Data")
    print("=" * 40)
    print(get_demo_summary())
    
    print("\n💡 Usage in Streamlit app:")
    print("from demo_data import get_demo_user, get_demo_results")
    print("user = get_demo_user('fresh_graduate')")
    print("results = get_demo_results('fresh_graduate')")
