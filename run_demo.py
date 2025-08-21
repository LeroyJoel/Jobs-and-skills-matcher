#!/usr/bin/env python3
"""
Quick Demo Runner for Jobs & Skills Matcher
This script helps you quickly set up and run the hackathon demo
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 10) or sys.version_info >= (3, 14):
        print("❌ Error: Python 3.10-3.13 is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['streamlit', 'pyyaml', 'crewai']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing_packages)
            print("✅ All packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please run: pip install -r requirements.txt")
            return False
    
    return True

def check_config_files():
    """Check if configuration files exist"""
    config_files = [
        'src/jobs_and_skills_matcher/config/agents.yaml',
        'src/jobs_and_skills_matcher/config/tasks.yaml'
    ]
    
    for config_file in config_files:
        if Path(config_file).exists():
            print(f"✅ {config_file} found")
        else:
            print(f"❌ {config_file} missing")
            return False
    
    return True

def run_streamlit():
    """Run the Streamlit app"""
    print("\n🚀 Starting Streamlit app...")
    print("📱 The app will open in your browser")
    print("🔍 Navigate to 'Live Demo' in the sidebar for the interactive demo")
    print("⏹️  Press Ctrl+C to stop the app")
    print("\n" + "="*50)
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n\n👋 Demo stopped. Thanks for trying it out!")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")

def main():
    """Main function to run the demo setup"""
    print("🎯 Jobs & Skills Matcher - Hackathon Demo Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Check config files
    if not check_config_files():
        print("❌ Configuration files missing. Please ensure the project structure is correct.")
        return
    
    print("\n✅ All checks passed! Ready to run the demo.")
    
    # Ask user if they want to run the demo
    response = input("\n🚀 Would you like to start the Streamlit demo now? (y/n): ").lower()
    
    if response in ['y', 'yes']:
        run_streamlit()
    else:
        print("\n📋 To run the demo later, use:")
        print("   streamlit run streamlit_app.py")
        print("\n🎤 Good luck with your hackathon presentation!")

if __name__ == "__main__":
    main()
