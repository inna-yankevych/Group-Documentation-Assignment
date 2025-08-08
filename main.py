# Import custom modules and utilities.
from workout import WorkoutPlan     # For generate workout plans based on fitness level.
from utils import fetch_motivation, save_plan_to_file   # motivational and saving plan functions. 
from rich.console import Console    # For styled terminal output.
from user import User               # Class representing user attributes and validaton.

#   Create console object for Riech output.
console = Console()

class InvalidAgeError(Exception):
    
    """ Raised when the user's age is not between 18 and 65. """

    pass


def get_valid_input(prompt, validator, error_message='Invalid input.', exception_type=ValueError):

    """
    Prompts the user for input until the user quits or writes valid data.
    The arguments for this function are:
    - prompt: The message to display to the user.
    - validator: Is a function to validate the input.
    - error_message: The message to display if the validation fails.
    - exception_type: The exception to raise if the validation fails.

    It Returns a string with the validated user input.

    Notes: 
    - To exit the program type 'q'.
    """

    while True:
        try:
            value = input(prompt).strip()
            if value.lower() == 'q':
                console.print('[bold red]Exiting program. Goodbye![/bold red]')
                exit()
            
            if not validator(value):
                raise exception_type(error_message)
            
            return value
        
        except Exception as ve:
            console.print(f'[red]{ve} Please try again.[/red]')



def main():
    
    """
    The Main function that runs the training plan personalized for the user depending on their atributes.

    Features:
    - Collects and Stores user input for gender, age and fitness level.
    - Validates the input.
    - Creates a USER object and generates a personalized training plan based on the inputs.
    - Displays the plan and saves it into a .json file.
    - Shows a random motivational quote. 
    
    """

    try:
        #   Introduction Messages.
        console.print('[bold cyan]Welcome to the Personalised Training Program![/bold cyan]')
        console.print('[italic]Type "q" at any prompt to exit.[/italic]')


        #   Collect Gender.  
        gender = get_valid_input(
            'Enter your gender (male/female/other): ',
            lambda g: g.lower() in ['m', 'male', 'f', 'female', 'o', 'other'])
        
        gender_map = {'m': 'male', 'f': 'female', 'o': 'other'}
        gender = gender_map.get(gender.lower(), gender.lower())


        #   Collect and validate age.
        age = get_valid_input(
            'Enter your age: ',
            lambda a: a.isdigit() and User("temp", int(a), "temp").is_eligible(),
            "Sorry, this program is only for users between 18 and 65 years old.", 
            exception_type=InvalidAgeError)
        
        age = int(age)


        #   Collect Fitness Level.
        fitness = get_valid_input(
            'Enter fitness level (beginner/intermediate/advanced): ',
            lambda f: f.lower() in ['b', 'beginner', 'i', 'intermediate', 'a', 'advanced'])
        
        fitness_map = {'b': 'beginner', 'i': 'intermediate', 'a': 'advanced'}
        fitness = fitness_map.get(fitness.lower(), fitness.lower())


        #   Summary.
        console.print('\n[bold green]Summary of Your Choices:[/bold green]')
        console.print(f'Gender: [yellow]{gender}[/yellow]')
        console.print(f'Age: [yellow]{age}[/yellow]')
        console.print(f'Fitness Level: [yellow]{fitness}[/yellow]')


        #   Create User and generates workout plan.
        user = User(gender, age, fitness)
        workout = WorkoutPlan(user.gender, user.age, user.fitness_level)
        plan = workout.generate()


        #   Display Workout Plan.
        console.print('\n[bold green]Your Weekly Workout Plan:[/bold green]')
        for day, activity in plan.items():
            console.print(f'[yellow]{day}[/yellow]: {activity}')
        
        #   Save plan to file.
        save_plan_to_file(plan)

        #   Show motivational quote.
        quote = fetch_motivation()
        console.print(f'\n[italic magenta]Motivation of the day:[/italic magenta] {quote}')


    except (ValueError, InvalidAgeError) as e:
        #   Handle input errors.
        console.print(f'[red]{e}[/red]')
        #   Cath unexpected error.
    except Exception as e:
        console.print(f'[red]An unexpected error occurred:[/red] {e}')

#   Entry point to run the app.
if __name__ == "__main__":
    main()

