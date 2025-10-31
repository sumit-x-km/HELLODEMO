import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Hello World App")
window.geometry("500x400")  # width x height

# Create a label (text)
label = tk.Label(window, text="Hello, World!", font=("Arial", 50))
label.pack(pady=50)

# Run the window loop
window.mainloop()
