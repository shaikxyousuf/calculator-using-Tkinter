
import tkinter as tk


root = tk.Tk()                  
root.title("Calculator")        
root.geometry("300x400")        
root.resizable(False, False)    


entry = tk.Entry(
    root,                       
    font=("Arial", 18),          
    borderwidth=5,               
    relief="ridge",              
    justify="right"
)


entry.pack(fill="x", padx=10, pady=10)


def button_click(value):
    entry.insert(tk.END, value)  


def clear():
    entry.delete(0, tk.END)     


def calculate():
    try:
        expression = entry.get()    
        result = eval(expression)   
        entry.delete(0, tk.END)     
        entry.insert(0, result)     
    except:
        entry.delete(0, tk.END)     
        entry.insert(0, "Error")    


frame = tk.Frame(root)
frame.pack()


buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

row = 0    # Starting row
col = 0    # Starting column


for btn in buttons:

    
    if btn == "=":
        tk.Button(
            frame,
            text=btn,
            width=5,
            height=2,
            font=("Arial", 14),
            command=calculate
        ).grid(row=row, column=col, padx=5, pady=5)

    
    else:
        tk.Button(
            frame,
            text=btn,
            width=5,
            height=2,
            font=("Arial", 14),
            command=lambda b=btn: button_click(b)
        ).grid(row=row, column=col, padx=5, pady=5)

    col += 1  
    
    if col > 3:
        col = 0
        row += 1


tk.Button(
    root,
    text="Clear",
    width=20,
    height=2,
    font=("Arial", 14),
    command=clear
).pack(pady=10)


root.mainloop()
