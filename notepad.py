import tkinter as tk
from tkinter import messagebox as tmsg
from tkinter import filedialog as fd
import os

class Notepad:
    
    def __init__(self, master):
        
        self.master = master
        self.master.title("Untitled - Notepad")
        self.master.geometry("800x600")
        
        app_icon = tk.PhotoImage(file="notepad.png")
        self.master.iconphoto(False, app_icon)

        #Creating Text Area
        self.text_area = tk.Text(self.master, font = "Lucida 13")
        self.file = None
        self.text_area.pack(expand = True, fill = tk.BOTH)
        
        self.menu_interface()
        
        # Keyboard Bindings
        self.master.bind("<Control-n>", self.newfile)
        self.master.bind("<Control-o>", self.openfile)
        self.master.bind("<Control-s>", self.savefile)
        
        
    def menu_interface(self):
            
        #Creating Menu Bar
        menubar = tk.Menu(self.master)
    
        #Adding file menu and it's options
        filemenu = tk.Menu(menubar, tearoff = 0)
    
        filemenu.add_command(label = "New", command= self.newfile, accelerator="Ctrl+N")     #Create a new file
        filemenu.add_command(label= "Open", command = self.openfile, accelerator="Ctrl+O")   #Open a file
        filemenu.add_command(label = "Save", command = self.savefile, accelerator="Ctrl+S")   # Save a file
    
        filemenu.add_separator()
        filemenu.add_command(label = "Exit", command = self.exitapp)   #Exit the app
    
        menubar.add_cascade(label = "File", menu = filemenu)      #Adding file menu to menubar
    
    
        #Creating an edit menu and it's options
    
        editmenu = tk.Menu(menubar, tearoff = 0)
            
        editmenu.add_command(label = "Cut", command = self.cut, accelerator="Ctrl+X")       #Cut the text
        editmenu.add_command(label = "Copy", command = self.copy, accelerator="Ctrl+C")     #Copy the text
        editmenu.add_command(label = "Paste", command = self.paste, accelerator="Ctrl+V")   #Paste the text
    
        menubar.add_cascade(label = "Edit", menu = editmenu)      #Adding edit menu to menubar

    
        #Creating a help menu and it's options
    
        helpmenu = tk.Menu(menubar, tearoff = 0)
    
        helpmenu.add_command(label = "About", command = self.about)    #Adding an about section
    
        menubar.add_cascade(label = "Help", menu = helpmenu)      #Adding help menu to menubar
    
    
        self.master.configure(menu = menubar)
    
        #Adding a scrollbar to the text area
        scrollbar = tk.Scrollbar(self.master)
        scrollbar.pack(side = tk.RIGHT, fill = tk.Y)
        self.text_area.config(yscrollcommand = scrollbar.set)
        scrollbar.config(command = self.text_area.yview)
        
            
    
    #Function to create a new file
    def newfile(self, event=None):
  
        self.master.title("Untitled - Notepad")
        self.file = None
        self.text_area.delete(1.0, tk.END)

    #Function to open an existing file
    def openfile(self, event=None):
        
        self.file = fd.askopenfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        
        if self.file:
            self.master.title(f"{os.path.basename(self.file)} - Notepad")
            self.text_area.delete(1.0, "end-1c")
            with open(self.file, "r") as f:
              self.text_area.insert(1.0, f.read())

    #Function to save the current file
    def savefile(self, event=None):
        if self.file:
            with open(self.file, "w") as f:
                 f.write(self.text_area.get(1.0, "end-1c"))
            self.master.title(f"{os.path.basename(self.file)} - Notepad")
       
        else:
            self.file = fd.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
            if self.file:
                with open(self.file, "w") as f:
                   f.write(self.text_area.get(1.0, tk.END))
                self.master.title(f"{os.path.basename(self.file)} - Notepad")    

    #Function to exit the application
    def exitapp(self):
        self.master.destroy()

    #Function to cut text
    def cut(self, event=None):
        self.text_area.event_generate("<<Cut>>")

    #Function to copy text
    def copy(self, event=None):
        self.text_area.event_generate("<<Copy>>")

     #Function to paste text
    def paste(self, event=None):
        self.text_area.event_generate("<<Paste>>")

    #Function to show about information
    def about(self):
        tmsg.showinfo("Notepad", "This is a simple notepad application by Sameer Mandal.")        
    


if __name__ == "__main__":
    
    root = tk.Tk()
    notepad = Notepad(root)
    root.mainloop()