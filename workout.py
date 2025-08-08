class WorkoutPlan:

    """
        This class generates a weekly workout plan based on the user attributes:
        - gender: The user's gender converted to lowercase.
        - age: The user's age.
        - level: The user's level of physical condition (can be beginner, intermediate, or advanced, converted to lowercase).

        Returns a dictionary (dict) with the respective exercises for each day of the week according to the user's fitness level.

        Notes:
        - The user's gender or age doesn't impact on the pla; the class stores them for future use when new features are added.
    """
    
    def __init__(self, gender, age, level):
       
        #   Convert gender to lowercase.
        self.gender = gender.lower()
       
        #   Stores user's age.
        self.age = age
       
        #   Convert fitness level to lowercase and store it.
        self.level = level.lower()
    
    
    def generate(self):

        #   Dictionary with the workout plans for each fitness level
        plans = {
            "beginner": {
                "Monday": "Stretch + Brisk Walk",
                "Tuesday": "Bodyweight Squats",
                "Wednesday": "Rest",
                "Thursday": "Lunges",
                "Friday": "Core + Plank",
                "Saturday": "Situps",
                "Sunday": "Rest"
            },
            "intermediate": {
                "Monday": "Circuit Training",
                "Tuesday": "Upper Body + Jog",
                "Wednesday": "Core + Yoga",
                "Thursday": "HIIT + Lower Body",
                "Friday": "Recovery",
                "Saturday": "Full Body Strength",
                "Sunday": "Rest"
            },
            "advanced": {
                "Monday": "Heavy Lifting",
                "Tuesday": "Leg Day + Sprints",
                "Wednesday": "Back & Core",
                "Thursday": "HIIT",
                "Friday": "Endurance",
                "Saturday": "Strength Circuits",
                "Sunday": "Rest"
            }
        }


        #   Check if the fitness level is valid.
        if self.level not in plans:
            
            #   Raise an error if the level is not supported.
            raise ValueError(f"Unsupported fitness level: {self.level}. Please try again.")
        
        #   Returns the correct workout plan based on the fitness level of the user.
        return plans[self.level]

