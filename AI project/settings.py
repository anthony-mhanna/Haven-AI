from tkinter import messagebox

import customtkinter as ctk
from PIL import Image
import sqlite3


class SettingsFrame(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="white",
                         width=65,
                         height=150,
                         corner_radius=7)

        # Change Username Button
        self.change_username = ctk.CTkButton(self,
                                             text="Change Username",
                                             text_color="black",
                                             font=("Times New Roman",12),
                                             hover_color="#EAEAEA",
                                             fg_color="white",
                                             command=ChangeUsername)
        self.change_username.pack()

        # Change Password Button
        self.change_password = ctk.CTkButton(self,text="Change Password",
                                             text_color="black",
                                             font=("Times New Roman",12),
                                             hover_color="#EAEAEA",
                                             fg_color="white",
                                             command=ChangePassword)
        self.change_password.pack()

        # Log Out Button
        img_log = ctk.CTkImage(dark_image=Image.open("logout.png"),size=(12,12))

        self.log_out = ctk.CTkButton(self,text="Log Out",image=img_log,
                                     compound="left",font=("Times New Roman",12),
                                     text_color="black",
                                     hover_color="#EAEAEA",
                                     fg_color="white")
        self.log_out.pack()


class ChangeUsername(ctk.CTkToplevel):
    def __init__(self,master=None):
        super().__init__(master)
        self.title("Change Username")
        self.geometry("600x400")
        self.resizable(False, False)

        main = ctk.CTkLabel(self,
                            text="Update",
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

        title = ctk.CTkLabel(login_frame, text="Change Username",
                             font=("Times New Roman", 23),
                             text_color="black",
                             fg_color="white")
        title.place(x=35, y=4)

        self.old_username_entry = ctk.CTkEntry(login_frame, fg_color="white",
                                           placeholder_text="Enter Old Username",
                                           width=180,
                                           text_color="black",
                                           corner_radius=5,
                                           border_color="black",
                                           border_width=1)
        self.old_username_entry.place(x=30, y=50)

        self.new_username_entry = ctk.CTkEntry(login_frame,
                                           fg_color="white",
                                           border_width=1,
                                           text_color="black",
                                           border_color="black",
                                           placeholder_text="Enter New Username",
                                           corner_radius=5,
                                           width=180)
        self.new_username_entry.place(x=30, y=90)

        create_button1 = ctk.CTkButton(login_frame, text="Change",
                                       fg_color="black",
                                       text_color="white",
                                       font=("Times New Roman", 10),
                                       corner_radius=7,
                                       command=self.change_username)

        create_button1.place(x=45, y=140)

    def change_username(self):
        # Get User Input
        self.old = self.old_username_entry.get()
        self.new = self.new_username_entry.get()

        # Query database
        con = sqlite3.connect("clients_db.db")
        cursor = con.cursor()

        cursor.execute("UPDATE clients SET Username=:new WHERE Username=:Username",
                       {"new":self.new,
                                   "Username":self.old

                       })
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Username Changed Successfully")
        ChangeUsername.destroy(self)
    

class ChangePassword(ctk.CTkToplevel):
    def __init__(self,master=None):
        super().__init__(master)
        self.title("Change Password")
        self.geometry("600x400")
        self.resizable(False, False)

        main = ctk.CTkLabel(self,
                            text="Update",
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

        title = ctk.CTkLabel(login_frame, text="Change Password",
                             font=("Times New Roman", 23),
                             text_color="black",
                             fg_color="white")
        title.place(x=35, y=4)

        self.old_password_entry = ctk.CTkEntry(login_frame, fg_color="white",
                                           placeholder_text="Enter Old Password",
                                           width=180,
                                           text_color="black",
                                           corner_radius=5,
                                           border_color="black",
                                           border_width=1)
        self.old_password_entry.place(x=30, y=50)

        self.new_password_entry = ctk.CTkEntry(login_frame,
                                           fg_color="white",
                                           border_width=1,
                                           text_color="black",
                                           border_color="black",
                                           placeholder_text="Enter New Password",
                                           corner_radius=5,
                                           width=180)
        self.new_password_entry.place(x=30, y=90)

        create_button1 = ctk.CTkButton(login_frame, text="Change",
                                       fg_color="black",
                                       text_color="white",
                                       font=("Times New Roman", 10),
                                       corner_radius=7,
                                       command=self.change_password)

        create_button1.place(x=45, y=140)

    def change_password(self):
        # Get User Input
        self.old = self.old_password_entry.get()
        self.new = self.new_password_entry.get()

        # Query database
        con = sqlite3.connect("clients_db.db")
        cursor = con.cursor()

        cursor.execute("UPDATE clients SET Password=:new WHERE Password=:Password",
                       {"new":self.new,
                                   "Password":self.old

                       })
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Password Changed Successfully")
        ChangePassword.destroy(self)
