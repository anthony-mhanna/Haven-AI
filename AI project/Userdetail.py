import customtkinter as ctk
from PIL import Image

class Userframe(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,fg_color="white",width=100,height=100)

        self.username = ctk.CTkLabel(self, text="Not Logged IN",text_color="black")
        self.username.place(x=2,y=10)

        # Check History Button
        self.check_history = ctk.CTkButton(self,text="Check History",
                                           text_color="blue",
                                           fg_color="white",
                                           hover_color="white",
                                           font=("Times New Roman", 10),
                                           )
        self.check_history.place(x=-20,y=50)




class history_window(ctk.CTkToplevel):
    def __init__(self,master):
        super().__init__(master)
        self.geometry("200x200")
        self.title("History")
        self.resizable(False,False)

        self.main_frame = ctk.CTkFrame(self,width=200,height=200,
                                       fg_color="black")
        self.main_frame.pack()

        # Frames to be displayed for history
        self.frame_1 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")
        self.frame_2 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")
        self.frame_3 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")
        self.frame_4 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")
        self.frame_5 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")
        self.frame_6 = ctk.CTkFrame(self, width=200, height=200,fg_color="black")

        # Button instantiated for each frame
        self.button_1 = destory_button(self.frame_1)
        self.button_1.configure(command=self.destroy_frame1)
        self.button_2 = destory_button(self.frame_2)
        self.button_2.configure(command=self.destroy_frame2)
        self.button_3 = destory_button(self.frame_3)
        self.button_3.configure(command=self.destroy_frame3)
        self.button_4 = destory_button(self.frame_4)
        self.button_4.configure(command=self.destroy_frame4)
        self.button_5 = destory_button(self.frame_5)
        self.button_5.configure(command=self.destroy_frame5)
        self.button_6 = destory_button(self.frame_6)
        self.button_6.configure(command=self.destroy_frame6)

        # Place for the button on each frame
        self.button_1.place(x=120,y=2)
        self.button_2.place(x=120, y=2)
        self.button_3.place(x=120, y=2)
        self.button_4.place(x=120, y=2)
        self.button_5.place(x=120, y=2)
        self.button_6.place(x=120, y=2)


        # Buttons to diplay history pages
        self.convo_button = ctk.CTkButton(self.main_frame,text="Convo 1",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,command=self.pack_frame1)
        self.convo_button.place(x=2,y=70)

        self.convo2_button = ctk.CTkButton(self.main_frame, text="Convo 2",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,
                                          command=self.pack_frame2)
        self.convo2_button.place(x=2,y=100)

        self.convo3_button = ctk.CTkButton(self.main_frame, text="Convo 3",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,
                                           command=self.pack_frame3)
        self.convo3_button.place(x=70,y=70)
        self.convo4_button = ctk.CTkButton(self.main_frame, text="Convo 4",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,
                                           command=self.pack_frame4)
        self.convo4_button.place(x=70, y=100)

        self.convo5_button = ctk.CTkButton(self.main_frame, text="Convo 5",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,
                                           command=self.pack_frame5)
        self.convo5_button.place(x=135,y=70)
        self.convo6_button = ctk.CTkButton(self.main_frame, text="Convo 6",
                                          text_color="black",
                                          fg_color="#AAB3B4",
                                          hover_color="#EAEAEA",
                                          width=1,
                                           command=self.pack_frame6)
        self.convo6_button.place(x=135, y=100)

        # Frames to be displayed for history

    def pack_frame1(self):
        self.main_frame.forget()
        self.frame_1.pack()

    def pack_frame2(self):
        self.main_frame.forget()
        self.frame_2.pack()

    def pack_frame3(self):
        self.main_frame.forget()
        self.frame_3.pack()

    def pack_frame4(self):
        self.main_frame.forget()
        self.frame_4.pack()

    def pack_frame5(self):
        self.main_frame.forget()
        self.frame_5.pack()

    def pack_frame6(self):
        self.main_frame.forget()
        self.frame_6.pack()


    # Functions for destroy buttons
    def destroy_frame1(self):
        self.frame_1.forget()
        self.main_frame.pack()

    def destroy_frame2(self):
        self.frame_2.forget()
        self.main_frame.pack()

    def destroy_frame3(self):
        self.frame_3.forget()
        self.main_frame.pack()

    def destroy_frame4(self):
        self.frame_4.forget()
        self.main_frame.pack()

    def destroy_frame5(self):
        self.frame_5.forget()
        self.main_frame.pack()

    def destroy_frame6(self):
        self.frame_6.forget()
        self.main_frame.pack()


class destory_button(ctk.CTkButton):
    def __init__(self,master):
        img_X = ctk.CTkImage(light_image=Image.open("x-button.png"),size=(12,12))
        super().__init__(master,fg_color="black",
                         hover_color="black",
                         image=img_X,text="")



