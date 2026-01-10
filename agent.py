

#region --- Imports -----------------------------------------------------------


from config import MAX_ITERATIONS
from llm import call_ollama

from tools.base import Tool
from prompts.system import SYSTEM_PROMPT
from utils.parser import parse_response


#endregion --------------------------------------------------------------------




#region --- Agent Class -------------------------------------------------------


class Agent:
    def __init__(self, tools: list[Tool]):
        self.tools = {tool.name: tool for tool in tools}
        self.conversation_history = []  # Memory between messages
        self.current_trace = []  # Trace of actual message

    def _build_tools_description(self) -> str:
        return "\n".join([
            f"- {tool.name}: {tool.description}"
            for tool in self.tools.values()
        ])

    def _build_prompt(self, user_input: str, is_continuation: bool = False) -> str:
        prompt = ""

        # Add conversation history
        for entry in self.conversation_history:
            prompt += entry + "\n"

        # If it's a new message
        if not is_continuation:
            prompt += f"\nUser: {user_input}\n"

        # Add current trace
        for entry in self.current_trace:
            prompt += entry + "\n"

        return prompt

    def run(self, user_input: str) -> str:
        """
            Executes agent loop with memory
        """

        system = SYSTEM_PROMPT.format(tools_description=self._build_tools_description())
        self.current_trace = []

        for i in range(MAX_ITERATIONS):
            prompt = self._build_prompt(user_input, is_continuation=(i > 0))
            print(f"\n--- Iteration {i+1} ---")

            response = call_ollama(prompt, system)
            print(f"LLM Response:\n{response}")

            parsed = parse_response(response)
            print(f"\nParsed: type={parsed['type']}, action={parsed['action']}")

            if parsed["type"] == "final":
                # Save conversation history
                self.conversation_history.append(f"User: {user_input}")
                self.conversation_history.append(f"Assistant: {parsed['final_answer']}")
                return parsed["final_answer"]

            elif parsed["type"] == "action":
                action = parsed["action"]
                action_input = parsed["action_input"]

                if action in self.tools:
                    observation = self.tools[action].run(action_input)
                    print(f"Tool '{action}' returned: {observation}")
                else:
                    observation = f"Error: Tool '{action}' not found"

                # Add actual trace
                if parsed["thought"]:
                    self.current_trace.append(f"Thought: {parsed['thought']}")
                self.current_trace.append(f"Action: {action}")
                self.current_trace.append(f"Action Input: {action_input}")
                self.current_trace.append(f"Observation: {observation}")

            else:
                # Response not parsed correctly
                print("\n Could not parse response, treating as final answer")
                self.conversation_history.append(f"User: {user_input}")
                self.conversation_history.append(f"Assistant: {response}")
                return response

        return "Max iterations reached without final answer"

    def clear_memory(self):
        """
        Clears conversation history
        """
        self.conversation_history = []
        print("Memory cleared")

#endregion --------------------------------------------------------------------
