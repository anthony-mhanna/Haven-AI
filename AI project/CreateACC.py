import customtkinter as ctk
from tkinter import messagebox
import sqlite3

colour="#D4DBDD"

class Create(ctk.CTkToplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("Create Account")
        self.geometry("600x400")
        self.resizable(False, False)

        main = ctk.CTkLabel(self,
                            text="Create Account",
                            font=("Times New Roman", 25, "bold"),
                            fg_color="#AAB3B4",
                            text_color="black",
                            width=600, height=33
                            )
        main.pack()

        grey_frame = ctk.CTkFrame(self,
                                  fg_color="#AAB3B4",
                                  width=300, height=280,
                                  border_width=1,
                                  border_color="black")
        grey_frame.place(x=150, y=70)

        login_frame = ctk.CTkFrame(self,
                                   fg_color="white",
                                   width=240,
                                   height=215,
                                   border_color="black",
                                   border_width=1,
                                   corner_radius=0)
        login_frame.place(x=180, y=100)

        title = ctk.CTkLabel(login_frame, text="Create",
                             font=("Times New Roman", 23),
                             text_color="black",
                             fg_color="white")
        title.place(x=89, y=4)

        self.username_entry = ctk.CTkEntry(login_frame, fg_color="white",
                                               placeholder_text="Enter Username",
                                               width=180,
                                               text_color="black",
                                               corner_radius=5,
                                               border_color="black",
                                               border_width=1)
        self.username_entry.place(x=30, y=50)

        self.password_entry = ctk.CTkEntry(login_frame,
                                               fg_color="white",
                                               border_width=1,
                                               text_color="black",
                                               border_color="black",
                                               placeholder_text="Enter Password",
                                               corner_radius=5,
                                               width=180)
        self.password_entry.place(x=30, y=90)

        self.cp_entry = ctk.CTkEntry(login_frame,
                                 fg_color="white",
                                 border_width=1,
                                 text_color="black",
                                 border_color="black",
                                 placeholder_text="Confirm Password",
                                 corner_radius=5,
                                 width=180)

        self.cp_entry.place(x=30, y=125)

        create_button1 = ctk.CTkButton(login_frame,text="Create Account",
                                fg_color="black",
                                text_color="white",
                                font=("Times New Roman", 10),
                                command=self.create_account,
                                corner_radius=7)

        create_button1.place(x=45, y=165)

    def create_account(self):
        userget = self.username_entry.get() # Get the input of the user from the entry widget
        passwordget = self.password_entry.get() # Get the input of the user from the entry wdiget
        confirmget = self.cp_entry.get() # Get the confirm password input from the entry widget
        if confirmget == passwordget: # To make sure that the user copies the password correctly
            con = sqlite3.connect("clients_db.db") # Make a connection with the database file
            cursor = con.cursor() # Cursor to perform commands

           # The query of the database
            cursor.execute("INSERT INTO clients(Username,Password) VALUES(:Username,:Password)",
                           {
                               'Username': self.username_entry.get(),
                               'Password': self.password_entry.get()

                           })

            con.commit()
            con.close()

            self.username_entry.delete(0, ctk.END) # Delete username inside entry widget
            self.password_entry.delete(0, ctk.END) # Delete password inside entry widget
            self.cp_entry.delete(0, ctk.END) # Delete confirm password
            # Information box to let the user know if it was succesful
            successful_create = messagebox.showinfo(title="Account Created",
                                                    message="Your account has been created now you can login")
            Create.destroy(self)

        else:
            self.passworderror = messagebox.showerror(title="Invalid Password Match",
                                                      message="Check that both passwords match.")








