from tkinter import *
window = Tk()
window.title("Event Handler")
window.geometry("100x100")

def handle_keybord(event):
    print(event.char)

window.bind("<Key>", handle_keybord)

def handle_click(event):
    print("\nThe button was clicked!")

button = Button(text= "Click me!")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()
