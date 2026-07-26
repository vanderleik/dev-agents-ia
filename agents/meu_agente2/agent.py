from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm

root_agent = Agent(
    name="meu_agente2",
    instruction="""
        Escreva um código Python que imprima 'Olá Mundo!' usando a função `print()`.
        Certifique-se de que o código seja simples e fácil de entender.
    """,
    # model="gemini-3.5-flash-lite"
    model=LiteLlm(model="anthropic/claude-sonnet-4-6")
    )