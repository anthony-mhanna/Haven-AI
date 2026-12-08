# File libraries
import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
from PyPDF2 import PdfReader
from PIL import Image

# Text Feature Libraries
from tkinter import font
from tkinter import colorchooser


class Journal(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Journal")
        self.geometry("600x400")
        self.resizable(False, False)

        # Frame for Text Box
        self.main_frame = ctk.CTkFrame(self,fg_color="white",
                                       width=100,
                                       height=255)
        self.main_frame.place(x=130, y=20)

        # Scrollbar for the Text Widget
        self.scroll = tk.Scrollbar(self.main_frame,orient="vertical")
        self.scroll.pack(side="right", fill="y")


        # Text Box
        self.text_box = tk.Text(self.main_frame,width=50,
                                height=255,
                                font=("Times New Roman", 12),
                                bg="white",
                                fg="black",
                                yscrollcommand=self.scroll.set,
                                wrap="word",
                                exportselection=False,
                                undo=True)
        self.text_box.pack(side="left")

        # Configure Scroll
        self.scroll.configure(command=self.text_box.yview)

        # To show whether file has been opened
        self.open_status = False

        # Initiation of Menu
        self.menu = tk.Menu(self) # Create menu bar
        self.configure(menu=self.menu) # Configure it again which is a rule

        # File Menu
        self.file_feature = tk.Menu(self.menu, tearoff=False) # Create File attribute in menu bar
        self.menu.add_cascade(label="File", menu=self.file_feature) # Give the attribute the name file
        self.file_feature.add_command(label="New",command=self.new_file) # Add New command within File attribute
        self.file_feature.add_command(label="Open",command=self.open) # Add Open command within File attribute
        self.file_feature.add_command(label="Save",command=self.save_file) # Add Save command within File attribute
        self.file_feature.add_command(label="Save as",command=self.save_as) # Add Save as command within File attribute
        self.file_feature.add_separator() # Add a separator like the ones separating the categories in vertbar
        self.file_feature.add_command(label="Exit") # Add Exit command within File attribute

        # Edit Menu
        self.edit_menu = tk.Menu(self.menu, tearoff=False) # add Edit attribute in menu bar
        self.menu.add_cascade(label="Edit", menu=self.edit_menu) # Give the attribute the name Edit
        self.edit_menu.add_command(label="Copy",accelerator="Ctrl+C") # Add Copy command with annotation of Ctrl C
        self.edit_menu.add_command(label="Paste",accelerator="Ctrl+V") # Add Paste command with annotation of Ctrl V
        self.edit_menu.add_separator()
        self.edit_menu.add_command(label="Undo",command=self.text_box.edit_undo,accelerator="Ctrl+Z") # Add Undo command with annotation of Ctrl Z
        self.edit_menu.add_command(label="Redo",command=self.text_box.edit_redo,accelerator="Ctrl+Y") # Add Redo command with annotation of Ctrl Y


        # Status bar on the bottom right
        self.status = ctk.CTkLabel(self,font=("Times New Roman", 9),
                                   text="Waiting...",
                                   text_color="white",
                                   fg_color="#1E1E1E")
        self.status.place(relx=1,rely=1,anchor="se")

        # Frame for Text Features
        self.text_feature_frame = ctk.CTkFrame(self,fg_color="#EAEAEA",height=21,
                                               corner_radius=0,
                                               border_color="black",
                                               border_width=1)
        self.text_feature_frame.pack(fill="x")
        # Image for the text feature buttons
        img_bold = ctk.CTkImage(light_image=Image.open("Bold.png"),size=(12,12))
        img_italic = ctk.CTkImage(light_image=Image.open("Itallic.png"),size=(11,11))
        img_text_color = ctk.CTkImage(light_image=Image.open("text_color.png"),size=(12,12))

        # Displaying Buttons
        self.bold_button = ctk.CTkButton(self,text="",fg_color="#EAEAEA",
                                         hover_color="white",
                                         image=img_bold,
                                         width=1,height=1,
                                         command=self.bold)
        self.bold_button.place(x=5,y=1)

        self.itallic_button = ctk.CTkButton(self,text="",fg_color="#EAEAEA",
                                            hover_color="white",
                                            image=img_italic,
                                            width=1,
                                            height=1,
                                            command=self.itallic)
        self.itallic_button.place(x=27,y=1)

        self.text_color_button = ctk.CTkButton(self,text="",fg_color="#EAEAEA",
                                               hover_color="white",
                                               image=img_text_color,
                                               width=1,
                                               height=1,
                                               command=self.change_color)
        self.text_color_button.place(x=51,y=1)


    # Text Feature Functions
    def change_color(self):
        self.color_chooser = colorchooser.askcolor()[1] # Open a window or frame tha will ask user to choose color
        self.color_font = font.Font(self.text_box, self.text_box.cget("font")) # This is the selected text

        # Create a Tag
        self.text_box.tag_config("colored", font=self.color_font,
                                 foreground=self.color_chooser) # Configure to chosen color and keep font and everything else the same

        # Current Tag
        self.current_tag = self.text_box.tag_names("sel.first")

        # If statement for already BOLD text
        if "colored" in self.current_tag:
            self.text_box.tag_remove("colored", "sel.first", "sel.last")
        else:
            self.text_box.tag_add("colored", "sel.first", "sel.last")

    def itallic(self):
        self.itallic_font = font.Font(self.text_box,self.text_box.cget("font"))
        self.itallic_font.configure(slant="italic")

        # Create a Tag
        self.text_box.tag_config("italic",font=self.itallic_font)

        # Current Tag
        self.current_tag = self.text_box.tag_names("sel.first")

        # If statement for already BOLD text
        if "italic" in self.current_tag:
            self.text_box.tag_remove("italic","sel.first","sel.last")
        else:
            self.text_box.tag_add("italic","sel.first","sel.last")


    def bold(self):
        self.bold_font = font.Font(self.text_box,self.text_box.cget("font")) # Get text that is selected from document
        self.bold_font.configure(weight="bold") # Change to bold

        # Create a Tag
        self.text_box.tag_config("bold",font=self.bold_font)

        # Current Tag
        self.current_tag = self.text_box.tag_names("sel.first")

        # If statement for already BOLD text
        if "bold" in self.current_tag:
            self.text_box.tag_remove("bold","sel.first","sel.last")
        else:
            self.text_box.tag_add("bold","sel.first","sel.last")

    # File Functions
    def new_file(self):
        self.status.configure(text="New File")
        self.text_box.delete("1.0",ctk.END)
        self.open_status = False


    def open(self):
        self.text_box.delete("1.0",ctk.END) # Delete ny previous unneeded text
        # Use file dialog library to call open command and pass needed file types
        self.target_file = filedialog.askopenfilename(filetypes=(("Text File","*.txt*"),("PDF Files","*.pdf*"),("All Files","*.*")))


        # Open File
        if self.target_file.endswith(".pdf"): # If it is a PDF file
            file_object = open(self.target_file,"rb") # Open file and read
            pdf_reader = PdfReader(file_object) # Use PDF reader to read correctly
            pages = len(pdf_reader.pages) # Check how many pages
            final_pdf = pdf_reader.pages[pages-1] # Identify exact number of pages since 0 indexed
            self.text_box.insert("1.0",final_pdf.extract_text()) # Insert extracted text in document
            self.open_status = True # Open status is true
            self.status.configure(text="Opened!") # Status bar changed to opened

        else:
            self.open_target = open(self.target_file, "r", encoding="utf-8") # Open file
            self.text_box.insert("1.0", self.open_target.read()) # Simply copy text to document
            self.open_target.close() # Close used file
            self.open_status = True
            self.status.configure(text="Opened!")

    def save_as(self):
        self.object_file = filedialog.asksaveasfile(filetypes=(("Text Files","*.txt*"),("PDF Files","*.pdf*")))

        if self.object_file:
            # Status Bar Update
            name = self.object_file.name # File given identifier name
            self.status.configure(text="Saved As!") # Update status bar to saved as

            #Save
            self.saved_file = open(name, "w") # Open file and write which is "w"
            self.saved_file.write(self.text_box.get("1.0",'end')) # Write all text in the saved file
            self.saved_file.close() # Close file
            self.text_box.delete("1.0",ctk.END) # Delete past text

    def save_file(self):
        if self.open_status:
            self.wanted_file = open(self.target_file, "w")
            self.wanted_file.write(self.text_box.get("1.0",'end'))
            self.wanted_file.close()
            self.status.configure(text="Saved File!")

        else:
            self.save_as()








