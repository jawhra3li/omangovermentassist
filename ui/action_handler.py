
from tools.action_executor import ActionExecutor

executor = ActionExecutor()


def handle_ui_action(action):

    if not action:
        return None

    return executor.execute(action)
    
    
