import customtkinter as ctk
from tkinter import messagebox
import sqlite3

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class Login(ctk.CTkToplevel):
    def __init__(self1,master):
        super().__init__(master)
        self1.title("Login")
        self1.geometry("600x400")
        self1.resizable(False, False)
        self1.LOGGED = False

        main = ctk.CTkLabel(self1,
                            text="Login Page",
                            font=("Times New Roman", 25,"bold"),
                            fg_color="#AAB3B4",
                            text_color="black",
                            width=600,height=33
                            )
        main.pack()

        grey_frame = ctk.CTkFrame(self1,
                                  fg_color="#AAB3B4",
                                  width=300,height=280,
                                  border_width=1,
                                  border_color="black")
        grey_frame.place(x=150, y=70)


        login_frame = ctk.CTkFrame(self1,
                                   fg_color="white",
                                   width=240,
                                   height=215,
                                   border_color="black",
                                   border_width=1,
                                   corner_radius=0)
        login_frame.place(x=180, y=100)

        title = ctk.CTkLabel(login_frame, text="Login",
                             font=("Times New Roman", 23),
                             text_color="black",
                             fg_color="white")
        title.place(x=89, y=4)

        self1.logusername_entry = ctk.CTkEntry(login_frame, fg_color="white",
                                               placeholder_text="Enter Username",
                                               width=180,
                                               text_color="black",
                                               corner_radius=5,
                                               border_color="black",
                                               border_width=1)
        self1.logusername_entry.place(x=30, y=70)


        self1.logpassword_entry = ctk.CTkEntry(login_frame,
                                               fg_color="white",
                                               border_width=1,
                                               text_color="black",
                                               border_color="black",
                                               show="*",
                                               placeholder_text="Enter Password",
                                               corner_radius=5,
                                               width=180)
        self1.logpassword_entry.place(x=30, y=110)

        self1.confirm = ctk.CTkButton(login_frame, text="Confirm",
                         fg_color="black",
                         text_color="white",
                         font=("Times New Roman", 10),
                         corner_radius=7)
        self1.confirm.place(x=45, y=150)

        create_label = ctk.CTkLabel(login_frame, text="Dont have an account?",
                                    text_color="black",
                                    font=("Times New Roman", 8))
        create_label.place(x=7, y=180)

        self1.create_account = ctk.CTkButton(login_frame, text="Create account",
                                       fg_color="white",
                                       width=1,
                                       text_color="blue",
                                       hover_color="white",
                                       font=("Times New Roman", 8)
                                       )
        self1.create_account.place(x=80, y=180)





