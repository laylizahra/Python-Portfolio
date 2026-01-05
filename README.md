Tkinter Scientific Calculator (Python)
A desktop calculator application built with Python and Tkinter. This project demonstrates GUI development, event-driven programming, and controlled expression evaluation with support for both basic arithmetic and common scientific operations.

Overview
This calculator provides an interactive interface for entering mathematical expressions and computing results in real time. It includes a set of scientific functions and constants, along with input preprocessing to support operators that are not directly compatible with Python syntax (e.g., ^ for exponentiation and % for percentages).

Features
Clean Tkinter-based GUI with an input display and button grid layout

Basic arithmetic operations: addition, subtraction, multiplication, and division

Exponentiation using ^ (internally converted to Python **)

Percentage handling (e.g., 50% interpreted as 50/100)

Scientific functions: sqrt, sin, cos, tan, log, exp

Mathematical constants: pi, e

Input controls:

C clears the current input

AC resets the entire expression

Exception handling that displays "Error" for invalid expressions

Technical Implementation
GUI layer: Implemented using Tkinter widgets (Tk, Frame, Entry, Button) with a structured layout and custom styling.

Expression building: Button clicks append tokens into a shared expression string, synchronized with a Tkinter StringVar.

Preprocessing: Regular expressions (re) are used to transform user input into an evaluable Python expression:

^ → **

% → division by 100

Evaluation: The final expression is computed using eval() with:

__builtins__ disabled to reduce exposure to unsafe operations

A restricted whitelist of allowed math functions and constants (from math)
