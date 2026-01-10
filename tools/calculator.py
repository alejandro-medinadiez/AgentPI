

#region --- Imports -----------------------------------------------------------


import re

from tools.base import Tool


#endregion --------------------------------------------------------------------




#region --- Calculator Tool --------------------------------------------------------


class CalculatorTool(Tool):

    @property
    def name(self) -> str:
        return "calculator"

    @property
    def description(self) -> str:
        return "Performs math calculations. Input should be a mathematical expression like '2 + 2' or '(10 * 5) / 2'"

    def run(self, input_text: str) -> str:
        try:
            # Clean input
            cleaned = input_text.strip()

            # Allow decimal point pi as a number
            cleaned = cleaned.replace("pi", "3.14159265359")

            # Only allow safe characters
            if not re.match(r'^[\d\s\+\-\*\/\.\(\)]+$', cleaned):
                return "Error: Invalid characters in expression"
            cleaned = cleaned.replace("^", "**")
            result = eval(cleaned)  # En producción, usar ast.literal_eval o parser seguro
            return str(round(result, 6))
        except Exception as e:
            return f"Error: {e}"

#endregion --------------------------------------------------------------------
