import customtkinter as ctk
import tkinter as tk
import matplotlib.pyplot as mat
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg





class MoodTracker(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master,width=830,height=640,fg_color="#1E1E1E")

        # Graph Initiation
        self.graph_frame = ctk.CTkFrame(self,fg_color="red",width=293,
                                        height=293)
        self.graph_frame.place(x=240,y=39)

        # Graph Initiation
        self.figure = mat.Figure(figsize=(4, 4), dpi=110)
        self.figure_plot = self.figure.add_subplot(1, 1, 1)

        self.line_graph = FigureCanvasTkAgg(self.figure, self.graph_frame)
        self.line_graph.get_tk_widget().place(x=0, y=0)

        self.daily_questions = ctk.CTkButton(self,text="Daily Questions",
                                             text_color="black",
                                             fg_color="#AAB3B4",
                                             hover_color="#242424",
                                             width=200,height=30,
                                             corner_radius=7,
                                             border_color="black",
                                             border_width=1,
                                             font=("Times New Roman",14)
                                             )

        self.daily_questions.place(x=280,y=350)


class Form(ctk.CTkToplevel):
    def __init__(self,master):
        super().__init__(master)
        self.title("Form-Questions")
        self.geometry("300x400")

        self.form_frame = ctk.CTkScrollableFrame(self,width=300,height=400,
                                                 fg_color="white")
        self.form_frame.pack()

        # Design and questions
        self.question_1 = ctk.CTkLabel(self.form_frame,
                                       text="Has Jarvis helped you so far?",
                                       font=("Times New Roman",12),
                                       text_color="black",
                                       fg_color="white")
        self.question_1.grid(row=0,column=0,sticky="w")
        self.yes_1 = tk.Radiobutton(self.form_frame,text="Yes",
                                    value=7,
                                    )
        self.yes_1.grid(row=1, column=0, sticky='w')
        self.no_1 = tk.Radiobutton(self.form_frame,text="No",value=1,
                                   )
        self.no_1.grid(row=2,column=0, sticky='w')

        self.question_2 = ctk.CTkLabel(self.form_frame,
                                       text="Are you bothered about yourself?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_2.grid(row=3, column=0,sticky="w")
        self.yes_2 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=5,
                                    )
        self.yes_2.grid(row=4, column=0, sticky='w')
        self.no_2 = tk.Radiobutton(self.form_frame, text="No", value=12,
                                   )
        self.no_2.grid(row=5, column=0, sticky='w')

        self.question_3 = ctk.CTkLabel(self.form_frame,
                                       text="Will you continue to benefit from Jarvis?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_3.grid(row=6, column=0,sticky="w")
        self.yes_3 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=8,
                                    )
        self.yes_3.grid(row=7, column=0, sticky='w')
        self.no_3 = tk.Radiobutton(self.form_frame, text="No", value=4,
                                   )
        self.no_3.grid(row=8, column=0, sticky='w')

        self.question_4 = ctk.CTkLabel(self.form_frame,
                                       text="Do you feel like you can express your feelings to anyone?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_4.grid(row=9, column=0,sticky="w")
        self.yes_4 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=15,
                                    )
        self.yes_4.grid(row=10, column=0, sticky='w')
        self.no_4 = tk.Radiobutton(self.form_frame, text="No", value=5,
                                   )
        self.no_4.grid(row=11, column=0, sticky='w')

        self.question_5 = ctk.CTkLabel(self.form_frame,
                                       text="Do you feel alone?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_5.grid(row=12, column=0,sticky="w")
        self.yes_5 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=4,
                                    )
        self.yes_5.grid(row=13, column=0, sticky='w')
        self.no_5 = tk.Radiobutton(self.form_frame, text="No", value=15,
                                   )
        self.no_5.grid(row=14, column=0, sticky='w')

        self.question_6 = ctk.CTkLabel(self.form_frame,
                                       text="Have you asked anybody for help?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_6.grid(row=15, column=0,sticky="w")
        self.yes_6 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=7,
                                    )
        self.yes_6.grid(row=16, column=0, sticky='w')
        self.no_6 = tk.Radiobutton(self.form_frame, text="No", value=2,
                                   )
        self.no_6.grid(row=17, column=0, sticky='w')

        self.question_7 = ctk.CTkLabel(self.form_frame,
                                       text="Do you think you will eventually get better?",
                                       font=("Times New Roman", 12),
                                       text_color="black",
                                       fg_color="white")
        self.question_7.grid(row=18, column=0,sticky="w")
        self.yes_7 = tk.Radiobutton(self.form_frame, text="Yes",
                                    value=10,
                                    )
        self.yes_7.grid(row=19, column=0, sticky='w')
        self.no_7 = tk.Radiobutton(self.form_frame, text="No", value=5,
                                   )
        self.no_7.grid(row=20, column=0, sticky='w')

        # Submit Button
        self.submit = ctk.CTkButton(self.form_frame,text="Submit",
                                    text_color="black",
                                    hover_color="#242424",
                                    fg_color="#AAB3B4",
                                    font=("Times New Roman", 12),
                                    width=50,height=15)
        self.submit.grid(row=21, column=0)





