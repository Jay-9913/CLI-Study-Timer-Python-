# CLI Study Timer

A simple command-line study timer built in Python. Track your study sessions with Pomodoro-style timing, log your progress to CSV, and view your study history.

## Features

- Start timed study sessions
- Automatic session logging to CSV
- View study history and total time
- Keyboard interrupt handling (Ctrl+C to stop early)
- Logging to file for debugging

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Jay-9913/CLI-Study-Timer-Python-.git
   cd CLI-Study-Timer-Python-
   ```

2. Ensure Python 3 is installed on your system.

## Usage

### Start a Study Session
```bash
python timer.py start <minutes>
```
Example:
```bash
python timer.py start 25
```
This starts a 25-minute study session with a countdown timer.

### View Study History
```bash
python timer.py history
```
Displays all logged sessions and total study time.

### Help
```bash
python timer.py help
```
Shows usage information.

## Files

- `timer.py` - Main script
- `sessions.csv` - Logs study sessions (date and minutes)
- `timer.log` - Application logs
- `.gitignore` - Ignores generated files

## Requirements

- Python 3.x
- Standard library modules: `sys`, `csv`, `time`, `logging`, `pathlib`, `datetime`

## License

This project is open source. Feel free to use and modify.