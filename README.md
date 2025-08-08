# Welcome to TrainUP

TrainUP is a Python Terminal Application that generates a customised weekly workout plan based on user inputs: gender, age, and fitness level. It also provides a daily motivational quote to encourage your fitness journey.

---

## Purpose

According to the Australian Bureau of Statistics, the majority of Australians aged 15 years and over are not meeting the recommended levels of physical activity, with less than a quarter achieving national guidelines [(ABS, 2022)](https://www.abs.gov.au/statistics/health/health-conditions-and-risks/physical-activity/latest-release). This data highlights a widespread need for convenient and accessible fitness tools, as many people struggle with consistency, or unsure where to even begin. TrainUP solves that problem by generating a personalised weekly workout plan based on a user's age, gender, and fitness level. It offers fast, simple guidance, and a motivation boost, without using complex mobile apps or paid platforms such as MyFitnessPal, or Nike Training Club.

---

## Target Market

This application is designed for and aimed at:

- Anyone between the ages of 18 and 65
- Any kind of fitness level/experience as this app caters to beginners, intermediate and advanced levels
- Those with an interest or passion for sport/fitness
- Those in need of motivation and/or a lifestyle change
- Someone looking for structure and direction with their fitness

---

## Features

- Takes user input for gender, age, and fitness level
- Validates user input with helpful error messages
- Generates workout plans for beginner, intermediate, and advanced levels
- Outputs a variety of different styles of workouts
- Saves the generated workout plan as a JSON file (`data/workouts.json`)
- Displays a motivational quote each time the program runs
- Graceful error handling to prevent crashes
- Displays aesthetically pleasing format and user interface with 'rich' third-party library
- Exits gracefully if user types 'q' at any prompt

---

## Quickstart

Head over to the [Installation Guide](SETUP_INSTALL.md) for full setup instructions, system requirements and dependencies.

If you have already installed and need help using the app, head to the [Usage Guide](USAGE.md).

---

## Licensing and Ethical Impacts

This project uses the following third-party packages:
- ```rich``` (MIT License): For styled terminal output. The MIT license allows free personal/commercial use with attribution.

Freedom to Use and Modify:
- The MIT License allows anyone to use, modify, and distribute the software freely — promoting open collaboration and learning.

Ethical Attribution:
- Users are required to keep the original copyright and license notice, encouraging respectful acknowledgment of the original authors.

Supports Open Source Culture:
- Encourages ethical software development by fostering transparency, sharing, and innovation without legal or financial barriers.

Use at Your Own Risk:
- The license disclaims warranties, which means developers must ethically test and validate any software they build using ```rich```.

Please ensure compliance with these open-source licenses when distributing or modifying the app.

---

## Error Handling

The app gracefully handles:
- Invalid inputs (e.g., non-numeric age, invalid gender or fitness levels)
- Out-of-range ages (only accepts 18 to 65)
- File writing errors (e.g., missing folders)
- Program exit on typing ```q``` at any prompt

---

## Contact / Support 
For questions or feedback, please contact 16332@coderacademy.edu.au
Thank you for using the Personalised Training Program App! Keep pushing your limits!
