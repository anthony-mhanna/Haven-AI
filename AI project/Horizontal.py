import customtkinter as ctk
from PIL import Image
from loginPro import Login
from Userdetail import Userframe





class Userbutton(ctk.CTkFrame):
    def __init__(self, master):

        super().__init__(master)
        self.width = 1
        self.height = 1


        img_user = ctk.CTkImage(light_image=Image.open('UserIcon.png'),size=(20,20))
        self.user_button = ctk.CTkButton(self,width=1,
                                         text="",
                                         fg_color="#AAB3B4",
                                         image=img_user,
                                         hover_color="#AAB3B4",
                                         corner_radius=0,
                                         command=Userframe)

        self.user_button.image = img_user
        self.user_button.pack()




class Settings(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.width = 1
        self.height = 1


        img_settings = ctk.CTkImage(light_image=Image.open("originalsettings.png"),size=(20,20))
        self.settings_button = ctk.CTkButton(self,
                                             width=3,
                                             text="",
                                             fg_color="#AAB3B4",
                                             image=img_settings,
                                             hover_color="#AAB3B4",
                                             corner_radius=0
                                             )

        self.settings_button.image = img_settings
        self.settings_button.pack()


class Account(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.width = 1
        self.height = 1


        img_account = ctk.CTkImage(light_image=Image.open('plusoriginal.png'),size=(20,20))

        self.account_button = ctk.CTkButton(self,fg_color="#AAB3B4",
                                            width=3,
                                            text="",
                                            image=img_account,
                                            hover_color="#AAB3B4",
                                            corner_radius=0,
                                            command=Login)

        self.account_button.image = img_account
        self.account_button.pack()




















