#   Imports standart and third-party libraries.
import json     # For saving the workout plan to a .json file.
import os       # For hanlding file paths and directory creation.
from rich.console import Console    # For colorful terminal outputs.
import random   # For selecting random motivational quotes.

#   Console object for rich output formatting.
console = Console()

def save_plan_to_file(plan, path="data/workouts.json"):

    """
        This Function saves the workout plan to a JSON file.

        Parameters:
        - plan(dict): The workout to be saved
        - path(str): The file where the workout will be saved.

        Notes:
        - If the path directory doesn't exist, it creates it
        - When error occurs while saving the plan it displays an error message in RED. 
    """

    try:
       
        #   Create the directory if it doesn't exist.
        os.makedirs(os.path.dirname(path), exist_ok=True)

       
        #   Open the file in write mode and save the plan as JSON.
        with open(path, "w") as f:
            json.dump(plan, f, indent=2)

       
        #   Display a succes message with the file path.    
        console.print(f"[green]Workout plan saved to {os.path.abspath(path)}[/green]")

    except IOError as ioe:
       
        #   Haandle input errors and displays message in red.
        console.print(f"[red]I/O error when saving the plan: {ioe}[/red]")


#   List of motivational quotes used for encouragement.
local_quotes = [
   "Believe in yourself and all that you are.",
   "No pain, no gain!",
   "Don't limit your challenges—challenge your limits.",
   "Push harder than yesterday if you want a different tomorrow.",
   "Fall in love with taking care of yourself.",
   "Progress, not perfection.",
   "Your body can stand almost anything. It's your mind that you have to convince.",
   "Discipline is doing it even when you don't feel like it.",
   "Make yourself proud.",
   "The only bad workout is the one you didn't do.",
]

def fetch_motivation():

    """Returns a motivational quote from the (local_quotes) list."""
    
    return random.choice(local_quotes)

