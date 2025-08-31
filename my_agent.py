from agents import Agent, Runner , ModelSettings
from tool import processCommand
from utils.model import config


def aiProcess(command):
    agent = Agent(
        name = "Jarvis",
        instructions= "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud",
        model_settings = ModelSettings(
            temperature = 0.7,
            max_tokens = 100
        ),
        tools= [processCommand]
    )
    result = Runner.run_sync(agent, command , run_config=config )
    return result.final_output if result.final_output else "I'm sorry, I couldn't process that."