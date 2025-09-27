from colorama import Fore, Style


def fancy_step_tracker(current_step: int, total_steps: int) -> None:
    """
    Displays a fancy step tracker for the reflection process.
    
    Args:
        current_step (int): The current step number (0-indexed)
        total_steps (int): The total number of steps
    """
    step_display = current_step + 1  # Convert to 1-indexed for display
    print(f"{Fore.CYAN}{'='*50}")
    print(f"{Fore.CYAN}Step {step_display}/{total_steps} - Reflection Cycle")
    print(f"{Fore.CYAN}{'='*50}{Style.RESET_ALL}")