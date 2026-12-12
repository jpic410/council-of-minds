from analysis import Analysis

class Agent:
    def __init__(self, name, role, personality):
        self.name = name
        self.role = role
        self.personality = personality

    def introduction(self):
        return f"I am {self.name}, a {self.role}.\n"

    def evaluate(self, idea: str) -> Analysis:
        return Analysis(
            agent_name=self.name,
            initial_analysis= f"Initial analysis of {idea} from {self.name}!", #placeholder
            strengths=["strengths"],
            weakpoints=["weakness"],
            questions=[f"follow up questions for {idea}"],
        )

    def create_system_prompt(self) -> str:
        """Create a System prompt for this agent.

        Returns:
            String containing name, role and personality.
        """
        return f"You are {self.name}, a {self.role}.\nPersonality: {self.personality}."