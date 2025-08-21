from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class JobsAndSkillsMatcher():
    """JobsAndSkillsMatcher crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

# Agents and tasks are automatically created by the decorators below.
    @agent
    def jobs_skills_matcher(self) -> Agent:
        return Agent(
            config=self.agents_config['jobs_skills_matcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def training_recommender(self) -> Agent:
        return Agent(
            config=self.agents_config['training_recommender'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def career_path_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['career_path_advisor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def jobs_aggregator(self) -> Agent:
        return Agent(
            config=self.agents_config['jobs_aggregator'], # type: ignore[index]
            verbose=True
        )

# Tasks are automatically created by the decorators below.
    @task
    def jobs_skills_matcher_task(self) -> Task:
        return Task(
            config=self.tasks_config['jobs_skills_matcher_task'], # type: ignore[index]
        )
    
    @task
    def training_recommender_task(self) -> Task:
        return Task(
            config=self.tasks_config['training_recommender_task'], # type: ignore[index]
        )
    
    @task
    def career_path_advisor_task(self) -> Task:
        return Task(
            config=self.tasks_config['career_path_advisor_task'], # type: ignore[index]
        )
    
    @task
    def jobs_aggregator_task(self) -> Task:
        return Task(
            config=self.tasks_config['jobs_aggregator_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the JobsAndSkillsMatcher crew"""
    
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
