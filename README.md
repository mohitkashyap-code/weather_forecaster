# Weather Forecaster

Weather Forecaster is a lightweight Python application that estimates temperatures for the next 7 days using 365 days of historical data.

This project was built for educational purposes to learn Python, API integrations, dataset handling, and data analytics. Note that this is a simplified model utilizing three core parameters: `temperature_max`, `temperature_min`, and `temperature_mean`. It is designed for learning rather than highly accurate, real-world meteorological forecasting, which typically requires dozens of atmospheric variables.

As an open-source project under the MIT License, feel free to clone, modify, rebuild, and republish it however you like!

## Project Features

* **Data Aggregation**: Reads and processes a full year of historical climate data.
* **Statistical Estimation**: Predicts a 7-day trend using historical averages.
* **Multi-Platform Support**: Includes automation scripts for seamless setup on Linux, macOS, and Windows.
* **Isolated Environment**: Self-contained setup using Python virtual environments (`.venv`).

## Project Setup

### 1. Clone the Repository
Download the project files from GitHub to your local machine:
```bash
git clone https://github.com/mohitkashyap-code/weather_forecaster.git
```

### 2. Navigate to the Directory
Switch into the project root folder:
```bash
cd weather_forecaster
```

### 3. Automated Environment Setup
Run the setup script corresponding to your operating system to automatically build the virtual environment, upgrade `pip`, and install all necessary dependencies.

* **Linux / macOS Users**:
  ```bash
  chmod +x setup.sh
  ./setup.sh
  ```
* **Windows Users**:
  ```cmd
  setup.bat
  ```

### 4. Activate the Environment (If Needed)
If your terminal does not automatically place you inside the virtual environment after running the setup script, activate it manually:

* **Linux / macOS Users**:
  ```bash
  source .venv/bin/activate
  ```
* **Windows Users**:
  ```cmd
  .venv\Scripts\activate
  ```

## Running the Application

### Option A: Direct Python Execution (All Platforms)
Run the script using the Python interpreter inside your active virtual environment:
```bash
python main.py
```

### Option B: Native Script Execution (Linux / macOS Only)
Alternatively, you can grant execution permissions directly to the source file and run it natively:
```bash
chmod +x main.py
./main.py
```

## Repository Structure

```text
├── data/               # Historical weather datasets
├── src/                # Core application source code
├── .gitignore          # Files to ignore in Git version control
├── LICENSE             # MIT License file
├── README.md           # Project documentation
├── main.py             # Application entry point
├── requirements.txt    # Python package dependencies
├── setup.bat           # Windows automation setup script
└── setup.sh            # Linux/macOS automation setup script
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
