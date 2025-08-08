class User:

    """
    Represents a user with personal attributes:
    - gender: The user's gender converted to lowercase.
    - age: The user's age.
    - level: The user's level of physical condition (can be beginner, intermediate, or advanced, converted to lowercase).
    """


    def __init__(self, gender, age, fitness_level):
        
        #   Store gender in lowercase.
        self.gender = gender.lower()
        
        #   Store user's age.
        self.age = age
        
        #   Store fitness level in lowercase.
        self.fitness_level = fitness_level.lower()

        """Creates an instance for a new user using gender, age and fitness_level as arguments."""


    def is_eligible(self):
        
        """
        This function is to check if the user is elegible for a workout plan depending on their age.
        - Checks and returns True if user's age is between 18 and 65 inclusive; False otherwise. 
        """

        return 18 <= self.age <= 65
    
        

    def __str__(self):

        """
        Returns a representantion of the user object.
        - A string containing gender, age and fitness level.
        """
        
        return f"Gender: {self.gender}, Age: {self.age}, Fitness Level: {self.fitness_level}"
