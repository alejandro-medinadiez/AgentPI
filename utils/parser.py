

#region --- Imports -----------------------------------------------------------


import re


#endregion --------------------------------------------------------------------




#region --- Functions ---------------------------------------------------------


def parse_response(response: str) -> dict:
    """
    Parses LLM response
    Returns: {"type": "action"|"final", "thought": str, "action": str, "action_input": str, "final_answer": str}
    """
    result = {
        "type": None,
        "thought": "",
        "action": "",
        "action_input": "",
        "final_answer": ""
    }

    # Clean response
    response = response.strip()

    # Extract Thought
    thought_match = re.search(r'Thought:\s*(.+?)(?=Action:|Final Answer:|$)', response, re.DOTALL)
    if thought_match:
        result["thought"] = thought_match.group(1).strip()

    # Verify if it is Final Answer
    final_match = re.search(r'Final Answer:\s*(.+?)$', response, re.DOTALL)

    # Look for action, Verify if it is Action
    action_match = re.search(r'Action:\s*(\w+)', response)
    input_match = re.search(r'Action Input:\s*(.+?)(?=Thought:|Action:|$)', response, re.DOTALL)

    # If action before final answer, it's an action
    if action_match:
        action_pos = action_match.start()
        final_pos = final_match.start() if final_match else float('inf')

        if action_pos < final_pos:
            result["type"] = "action"
            result["action"] = action_match.group(1).strip().lower()
            if input_match:
                result["action_input"] = input_match.group(1).strip()
            return result

    # If final answer exists and no prior action, it's final
    if final_match:
        result["type"] = "final"
        result["final_answer"] = final_match.group(1).strip()
        return result

    # Could not be parsed - return raw
    result["type"] = "unknown"
    result["final_answer"] = response
    return result




    return result


#endregion --------------------------------------------------------------------