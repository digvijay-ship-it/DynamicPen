# ScreenPen 🖊️

A simple, lightweight Python application that allows you to draw directly on your screen. It acts as a transparent overlay, making it perfect for presentations, screen sharing, or quick annotations.

 
*(Suggestion: You can record a short GIF of the tool in action and replace the link above)*

## Features

- **Transparent Overlay:** Draw on a full-screen overlay without obscuring your work.
- **Multi-color Support:** Switch between Red, Blue, and Yellow pen colors instantly.
- **Toggle Mode:** Easily switch between drawing and normal mouse interaction.
- **Adjustable Pen Size:** Increase or decrease the pen thickness on the fly.
- **Quick Clear:** Instantly erase all drawings from the screen.
- **Global Shortcuts:** Control the application from anywhere using global keyboard shortcuts.

## Requirements

- Python 3.x
- `PyQt5`
- `pynput`

## Installation

1.  Make sure you have Python 3 installed on your system.

2.  Clone this repository or download the `pen.py` script.

3.  Install the required Python packages using pip:
    ```bash
    pip install PyQt5 pynput
    ```

## Usage

1.  Run the script from your terminal:
    ```bash
    python pen.py
    ```

2.  The application will launch in the background. Use the following keyboard shortcuts to control it:

    | Key(s)                 | Action                      |
    | ---------------------- | --------------------------- |
    | `Single Left Ctrl`     | Toggle drawing mode ON/OFF  |
    | `Double Left Ctrl`     | Clear all drawings          |
    | `=` (Equals key)       | Increase pen size           |
    | `-` (Minus key)        | Decrease pen size           |
    | `R`                    | Change pen color to Red     |
    | `B`                    | Change pen color to Blue    |
    | `Y`                    | Change pen color to Yellow  |
    | `Esc`                  | Exit the application        |

When drawing mode is active, simply click and drag your left mouse button to draw. When it's inactive, your mouse clicks will pass through to the windows underneath as normal.