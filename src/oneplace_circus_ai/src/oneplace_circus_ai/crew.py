from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List


@CrewBase
class OneplaceCircusAi():
    """OneplaceCircusAi crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def scenographer(self) -> Agent:
        return Agent(
            config=self.agents_config['scenographer'], 
            verbose=True
        )

    @agent
    def buc(self) -> Agent:
        return Agent(
            config=self.agents_config['buc'], 
            verbose=True
        )

    @agent
    def herflik(self) -> Agent:
        return Agent(
            config=self.agents_config['herflik'], 
            verbose=True
        )
        
    @agent
    def adrian(self) -> Agent:
        return Agent(
            config=self.agents_config['adrian'], 
            verbose=True
        )
        
    @agent
    def kacper(self) -> Agent:
        return Agent(
            config=self.agents_config['kacper'], 
            verbose=True
        )


    @task
    def story_buc_task(self) -> Task:
        return Task(
            config=self.tasks_config['story_buc_task']
        )


    @task
    def story_herflik_task(self) -> Task:
        return Task(
            config=self.tasks_config['story_herflik_task']
        )

    @task
    def story_adrian_task(self) -> Task:
        return Task(
            config=self.tasks_config['story_adrian_task']
        )
    
    @task
    def story_kacper_task(self) -> Task:
        return Task(
            config=self.tasks_config['story_kacper_task']
       )
        
    @task
    def comedy_scene_task(self) -> Task:
        return Task(
            config=self.tasks_config['comedy_scene_task']
        )

    @task
    def save_scene_task(self) -> Task:
        return Task(
            config=self.tasks_config['save_scene_task']
        )


    @crew
    def crew(self) -> Crew:
        """Creates the OneplaceCircusAi crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
