

#region --- Imports -----------------------------------------------------------


from tools.calculator import CalculatorTool
from agent import Agent


#endregion --------------------------------------------------------------------




#region --- Main function -----------------------------------------------------


def main():
    # Create tools
    tools = [CalculatorTool()]

    # Create Agent
    agent = Agent(tools)

    # Interactive loop
    print("=" * 50)
    print("OLLAMA AGENT - Escribe 'exit' para salir - Escribe 'clear' para borrar memoria")
    print("=" * 50)

    while True:
        user_input = input("\nTú: ").strip()
        if user_input.lower() in ['exit', 'quit', 'salir']:
            break

        if user_input.lower() == 'clear':
            agent.clear_memory()

        if not user_input:
            continue

        result = agent.run(user_input)
        print(f"\n>>> RESPUESTA FINAL: {result}")


#endregion --------------------------------------------------------------------




if __name__ == "__main__":
    main()
