# Setup and Installation Guide

## System Requirements

Windows users require Windows 8.1 and newer; MacOS users require MacOS High Sierra and newer

Storage requirements for the application is 108MB+ with the following breakdown:
- Python 80MB
- Application Source Files 33KB
- Third Party Package - 2.3MB
- Virtual Environment - 25MB

Minimum Memory/Ram requirement is 59.7MB; minimum CPU requirement is 2.0GHz or higher

System requirements such as Ram and CPU were estimated based on an observed resource usage during testing on a MacOS. 
During testing, the CPU usage remained below 1% in the Activity Monitor, demonstrating the app's minimal processing requirements.

---

## Software Dependencies

- Python 3.10 or newer
- `rich` 13.5.2

---

## Setup

1. Clone this repo or download the files.
   ```bash
   git clone https://github.com/your-username/fitness_planner_planner.git
   cd fitness_planner_planner
   ```

2. Create a virtual environment.
    MacOS/Linux:
    ```bash
    python3 -m venv venv     
    source venv/bin/activate
    ```
    Windows:
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

3. Install dependencies 
    ```bash
    pip install -r requirements.txt
    ```

4. To deactivate the virtual environment, run:
    ```bash 
    deactivate
    ```

---

## Usage

Once you are ready to start the app, head over to the [Usage Guide](USAGE.md)
