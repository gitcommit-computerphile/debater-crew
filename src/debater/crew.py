from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class Debater():
    """Debater crew — one debater argues both sides, a judge decides the winner."""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def debater(self) -> Agent:
        return Agent(
            config=self.agents_config['debater'],  # type: ignore[index]
            verbose=True,
        )

    @agent
    def judge(self) -> Agent:
        return Agent(
            config=self.agents_config['judge'],  # type: ignore[index]
            verbose=True,
        )

    @task
    def proposer_task(self) -> Task:
        return Task(
            config=self.tasks_config['proposer_task'],  # type: ignore[index]
            output_file='proposer_argument.md',
        )

    @task
    def opposer_task(self) -> Task:
        return Task(
            config=self.tasks_config['opposer_task'],  # type: ignore[index]
            output_file='opposer_argument.md',
        )

    @task
    def decider_task(self) -> Task:
        return Task(
            config=self.tasks_config['decider_task'],  # type: ignore[index]
            output_file='verdict.md',
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Debater crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )