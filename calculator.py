# PROJECT 1.0 
import tkinter as tk #import library tkinter for GUi in Python
import math #for mathematical function 
import re #patern matching and string replacement 

def button_click(item): #installation of click button for all buttons 
    global expression 
    expression += str(item)
    input_text.set(expression)

def button_clear():
    global expression
    expression = ""
    input_text.set("")

def button_all_clear():
    global expression
    expression = ""
    input_text.set("")

def button_equal():
    global expression
    try:
        expr = expression.replace('^', '**')
        expr = re.sub(r'(\d+(?:\.\d+)?)%', r'(\1 / 100)', expr)
        expr = re.sub(r'(\d+(?:\.\d+)?) \+ (\d+(?:\.\d+)?) / 100', r'\1 * (1 + \2 / 100)', expr)
        expr = re.sub(r'(\d+(?:\.\d+)?) - (\d+(?:\.\d+)?) / 100', r'\1 * (1 - \2 / 100)', expr)
        # Add math functions
        result = eval(expr, {"__builtins__": None}, {
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "pi": math.pi,
            "e": math.e,
            "abs": abs,
            "log": math.log,
            "exp": math.exp,
        
        })
        input_text.set(str(result))
        expression = str(result)
    except Exception as e:
        input_text.set("Error")
        expression = ""


window = tk.Tk()
window.title("Calculator")
window.geometry("400x500")
window.configure(bg="#FBD2EC")  

expression = ""
input_text = tk.StringVar()

# Create the input field with styling
input_frame = tk.Frame(window, bg="#FBD2EC")
input_frame.pack(pady=10)

input_field = tk.Entry(input_frame, textvariable=input_text, font=('arial', 20, 'bold'), 
                       width=25, justify=tk.RIGHT, bg="#D8DEE9", fg="#000000", bd=5, relief=tk.RIDGE)
input_field.pack()

# Create the button frame
button_frame = tk.Frame(window, bg="#FBD2EC")
button_frame.pack()

# Define buttons with colors and layout
buttons = [
    ('C', 1, 0, '#FFFFFF'), ('sqrt', 1, 1, "#FFFFFF"), ('^', 1 , 2, "#FFFFFF"), ('pi', 1, 3, "#FFFFFF"),
    ('exp', 2, 0, "#FCBAA6"), ('sin', 2, 1, '#FCBAA6'), ('cos', 2, 2, '#FCBAA6'), ('tan', 2, 3, '#FCBAA6'),
    ('e', 3, 0, "#FFB1B9"), ('log', 3, 1, '#FFB1B9'), ('%', 3, 2, '#FFB1B9'), ('AC', 3, 3, '#FFB1B9'),
    ('7', 4, 0, '#FFFDFE'), ('8', 4, 1, '#FFFDFE'), ('9', 4, 2, '#FFFDFE'), (':', 4, 3, '#FFFDFE'),
    ('4', 5, 0, '#FFB1B9'), ('5', 5, 1, '#FFB1B9'), ('6', 5, 2, '#FFB1B9'), ('*', 5, 3, '#FFB1B9'), 
    ('1', 6, 0, '#FFFDFE'), ('2', 6, 1, '#FFFDFE'), ('3', 6, 2, '#FFFDFE'), ('-', 6, 3, '#FFFDFE'),
    ('0', 7, 0, '#FFB1B9'), ('.', 7, 1, '#FFB1B9'), ('+', 7, 2, '#FFB1B9'), ('=', 7, 3, '#FFB1B9')
]

for (text, row, col, color) in buttons:
    if text == 'C':
        btn = tk.Button(button_frame, text=text, width=8, height=2, bg=color, fg="#2E3440", font=('arial', 12, 'bold'), command=button_clear)
    elif text == 'AC':
        btn = tk.Button(button_frame, text=text, width=8, height=2, bg=color, fg="#2E3440", font=('arial', 12, 'bold'), command=button_all_clear)
    elif text == '=':
        btn = tk.Button(button_frame, text=text, width=8, height=2, bg=color, fg="#2E3440", font=('arial', 12, 'bold'), command=button_equal)
    else:
        btn = tk.Button(button_frame, text=text, width=8, height=2, bg=color, fg="#2E3440", font=('arial', 12, 'bold'), command=lambda t=text: button_click(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

# Start the GUI event loop
window.mainloop()