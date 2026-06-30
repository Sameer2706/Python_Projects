import tkinter as tk
import tkinter.messagebox as tmsg

class Calculator:
    def __init__(self, master):
        
        self.master = master
        self.master.title("Calculator by Sameer")
        self.master.geometry("360x600")
        self.master.resizable(False, False)
        
        app_icon = tk.PhotoImage(file="calculator.png")
        self.master.iconphoto(False, app_icon)

        self.display_value = tk.StringVar()
        self.screen = tk.Entry(self.master, textvariable=self.display_value, font="comicsans 40 bold", state = "readonly", justify = "right", readonlybackground = "white")
        self.screen.pack(fill="x", pady=10, padx=10)

        self.create_interface()

    def create_interface(self):
        
        
        options = "\n123+\n456-\n789*\n0()/\n.xC="
        
        for option in options:
            
            if option == "\n":
                interface_frame = tk.Frame(self.master, bg="black")
                interface_frame.pack(fill="x")
                
            elif option == "=":
                button = tk.Button(interface_frame, text=option, font="comicsans 20 bold", fg="white", bg="green", padx=20, pady=20, width=2)
                button.pack(side="left", padx=5, pady=5)
                button.bind("<Button-1>", self.evaluate)
                
            else:
                button = tk.Button(interface_frame, text=option, font="comicsans 20 bold", fg="black", bg="lightblue", padx=20, pady=20, width=2)
                button.pack(side="left", padx=5, pady=5)
                button.bind("<Button-1>", self.evaluate)

    def evaluate(self, event):
        
        text = event.widget.cget("text")
        
        try:
            
            if text == "=":
                if self.display_value.get().isdigit():
                    value = int(self.display_value.get())
                else:
                    value = eval(self.screen.get())
                    
                self.display_value.set(value)
                
            elif text == "C":
                self.display_value.set("")
                
                
            elif text == "x":
                self.display_value.set(self.display_value.get()[:-1])
                
                
            else:
                self.display_value.set(self.display_value.get() + text)
                
                
        except ZeroDivisionError:
            tmsg.showerror("Error", "Division by zero is not allowed.")
            self.display_value.set("")
            
        except ValueError:
            tmsg.showerror("Error", "Invalid input.")
            self.display_value.set("")
          
            
        except SyntaxError:
            tmsg.showerror("Error", "Invalid syntax.")
            self.display_value.set("")
            
            
        except Exception as e:
            tmsg.showerror("Error", f"An error occurred: {str(e)}")
            self.display_value.set("")
            
            
if __name__ == "__main__":
    
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()