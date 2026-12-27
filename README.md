in progress
# Linux Keyboard Event Logger

A simple Python-based Linux project that demonstrates how keyboard input events can be captured and processed using the `evdev` library.

The project reads keyboard events directly from Linux input devices, converts supported key presses into readable characters, and saves the captured input to a local text file.

> **Educational Purpose:** This project is intended for learning Linux input event handling, Python system programming, and understanding how keyboard devices interact with the Linux kernel.

## Features

- Detects a keyboard input device automatically.
- Reads keyboard events using Linux `evdev`.
- Captures key-down events only.
- Supports basic character mapping:
  - Letters (A–Z)
  - Numbers (0–9)
  - Space
  - Enter
  - Tab
- Saves captured input to `data.txt`.
- Displays live input in the terminal.
- Generates a session summary containing:
  - Total captured characters.
  - Number of lines.
  - A short content preview.
- Stops when the Escape key is pressed.

## Requirements

- Linux operating system.
- Python 3.
- Root privileges or appropriate access to the input device.
- `evdev` Python library.

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
```

Install the required dependency:

```bash
pip install evdev
```

On Debian-based distributions such as Ubuntu, Kali Linux, and Pop!_OS, you can also install it using:

```bash
sudo apt install python3-evdev
```

## Usage

Run the script with root privileges:

```bash
sudo python3 main.py
```

The program will:

1. Search for an available keyboard device.
2. Start reading keyboard events.
3. Display captured input in the terminal.
4. Save the captured input into `data.txt` in the same directory as the script.
5. Stop when you press `Esc`.

## Project Structure

```text
Linux-Keyboard-Event-Logger/
│
├── main.py
├── data.txt
└── README.md
```

`data.txt` is generated automatically when the script runs.

## How It Works

The project uses the `evdev` library to communicate with Linux input devices.

**Main components:**

- `list_devices()`: Lists available input devices.
- `InputDevice()`: Opens an input device.
- `capabilities()`: Checks the device's
