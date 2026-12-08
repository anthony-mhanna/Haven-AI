# Base GUI Imports
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from Horizontal import *
from loginPro import Login
from CreateACC import Create
from Verticalbar import Vertical
from ResourcesFr import Toolframe
from journal import Journal
from Userdetail import history_window,Userframe
from MoodFrame import MoodTracker,Form
from musicplayer import MP3
from settings import SettingsFrame
from startup import POPUP

# AI Imports
import threading
import anthropic
from AIFrame import AIPage
from SwitchFrame import switch_AI

# Graph Imports
import pandas as pd

# Database libraries
import sqlite3

# Log Out Function
def log_out():
    if app.login_window.LOGGED:
        app.destroy()
        if __name__ == "__main__":
            new_app = MAINApp()
            new_app.mainloop()
            app.login_window.LOGGED = False





ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
yi=10
yx = 270

class MAINApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Mental Health")
        self.geometry("1000x1000")
        self.resizable(False, False)

        # Popup window
        POPUP(self)


        # Define and assign AI classes to MAINApp
        self.AI_page = AIPage(self)
        self.switch = switch_AI(self)
        self.switch.new_chat.configure(command=self.new_chat)
        # Configure AI page Send Button
        self.AI_page.send_button.configure(command=self.init_thread)
        # Resources relations
        self.tool_frame = Toolframe(self)
        self.tool_frame.journal_button.configure(command=self.show_journal)
        self.tool_frame.music_button.configure(command=self.initiate_mp3)
        # Mood Tracker Relations
        self.mood_tracker = MoodTracker(self)
        self.mood_tracker.daily_questions.configure(command=self.initiate_form)


        # Array for all Category Frames
        self.category_pages = [self.AI_page,self.switch,self.tool_frame,self.mood_tracker]

        # Variable for grouping of radio buttons
        self.y_var = tk.IntVar()
        self.y_var.set(1)

        self.y_var2 = tk.IntVar()
        self.y_var2.set(2)

        self.y_var3 = tk.IntVar()
        self.y_var3.set(3)

        self.y_var4 = tk.IntVar()
        self.y_var4.set(4)

        self.y_var5 = tk.IntVar()
        self.y_var5.set(5)

        self.y_var6 = tk.IntVar()
        self.y_var6.set(6)

        self.y_var7 = tk.IntVar()
        self.y_var7.set(7)

        # Login Instance
        self.login_window = Login(self)
        # Assign the confirm button with the login_acccess
        self.login_window.confirm.configure(command=self.login_access)
        self.login_window.create_account.configure(command=self.initiate_create)

        # Bind the withdrawal function when window is closed
        self.login_window.protocol(
            "WM_DELETE_WINDOW",
            self.withdraw_login )

        self.login_window.withdraw()

        # Settings Frame initiation
        self.settings_frame = SettingsFrame(self)
        self.settings_frame.log_out.configure(command=log_out)


       # Main Label
        mainlabel = ctk.CTkLabel(self,text="Haven AI",
                                 font=("Montserrat",25,"bold"),
                                 text_color="black",
                                 fg_color = "#AAB3B4",
                                 width=1000,
                                 height=40)
        mainlabel.pack()

        # Horizontal Bar
        self.userdetails = Userbutton(self) # Instantiate the user button
        self.userdetails.place(x=2, y=5) # Place it in suitable position
        self.userdetails.user_button.configure(command=self.user_show) # Will be explained in later stage

        self.settings_details = Settings(self) # Instantiate settings button
        self.settings_details.place(x=963, y=5) # Place it in suitable position in window
        self.settings_details.settings_button.configure(command=self.initiate_settings) # Will be explained in later stage

        self.login_button = Account(self) # Instantiate account button that allows login access
        self.login_button.place(x=35, y=5) # Place it in suitable position
        self.login_button.account_button.configure(command=self.login_window.deiconify) # Will be explained in later stage

        # Vertical Bar
        self.vertbar = Vertical(self) # Instantiate Vertical bar that contains all the categories
        self.vertbar.place(x=0, y=43)

        # Configure for all vertbar buttons
        self.vertbar.conversation.configure(command=self.change_conversation)
        self.vertbar.resources.configure(command=self.change_resources)
        self.vertbar.moodtrack.configure(command=self.change_mood)

        # Data list for graph
        self.data=[]

    # Initiation Methods and representation
    def withdraw_login(self):
        self.login_window.withdraw()

    def initiate_create(self):
        self.create_window = Create(self)
        self.create_window.grab_set()

    def initiate_mp3(self):
        self.music_window = MP3(self)

    def initiate_settings(self):
        self.settings_frame.place(x=870,y=43)
        self.settings_details.settings_button.configure(command=self.forget_settings)

    def forget_settings(self):
        self.settings_frame.place_forget()
        self.settings_details.settings_button.configure(command=self.initiate_settings)

    # All category frames
    def change_conversation(self):
        self.category_pages[2].place_forget()
        self.category_pages[3].place_forget()

        # Show wanted frames
        self.category_pages[0].place(x=255,y=43)
        self.category_pages[1].place(x=165,y=43)

    def change_resources(self):
        self.category_pages[0].place_forget()
        self.category_pages[1].place_forget()
        self.category_pages[3].place_forget()

        # Display Resources
        self.category_pages[2].place(x=163,y=43)

    def change_mood(self):
        self.category_pages[0].place_forget()
        self.category_pages[1].place_forget()
        self.category_pages[2].place_forget()
        # Show Mood Tracker
        self.category_pages[3].place(x=163,y=43)



    # Resources Journal
    def show_journal(self):
        self.text_editor = Journal(self)

    # Form for Mood Tracker
    def initiate_form(self):
        self.form = Form(self)

        # Configure for submit button
        self.form.submit.configure(command=self.submit_form)
        # First configure
        self.form.yes_1.configure(variable=self.y_var)
        self.form.no_1.configure(variable=self.y_var)
        # Second Configure
        self.form.yes_2.configure(variable=self.y_var2)
        self.form.no_2.configure(variable=self.y_var2)
        # Third Configuration
        self.form.yes_3.configure(variable=self.y_var3)
        self.form.no_3.configure(variable=self.y_var3)
        # Fourth Configuration
        self.form.yes_4.configure(variable=self.y_var4)
        self.form.no_4.configure(variable=self.y_var4)
        # Fifth Configuration
        self.form.yes_5.configure(variable=self.y_var5)
        self.form.no_5.configure(variable=self.y_var5)
        # Sixth Configuration
        self.form.yes_6.configure(variable=self.y_var6)
        self.form.no_6.configure(variable=self.y_var6)
        # Seventh Configuration
        self.form.yes_7.configure(variable=self.y_var7)
        self.form.no_7.configure(variable=self.y_var7)

    def submit_form(self):
       if self.login_window.LOGGED == True:

           # Get the selected option value
           self.answer_1 = self.y_var.get()
           self.answer_2 = self.y_var2.get()
           self.answer_3 = self.y_var3.get()
           self.answer_4 = self.y_var4.get()
           self.answer_5 = self.y_var5.get()
           self.answer_6 = self.y_var6.get()
           self.answer_7 = self.y_var7.get()

           # Initiate a tuple
           self.answer_tuple = (self.answer_1,
                                self.answer_2,
                                self.answer_3,
                                self.answer_4,
                                self.answer_5,
                                self.answer_6,
                                self.answer_7)

           # Insert into Database
           con = sqlite3.connect("clients_db.db") # Connection made to database
           cursor = con.cursor() # Cursor to execute commands

           for i in range(1, 8): # Insert answers in the moodInfo database
               cursor.execute(
                   "INSERT INTO moodInfo(question_id,choiceValue,Username) VALUES(:question_id,:choiceValue,:Username) ",
                   {'question_id': i,
                    'choiceValue': self.answer_tuple[i-1],
                    'Username': self.wanted_username
                    })
           con.commit()
           con.close()

           # Append that tuple in data list
           for i in range(1, len(self.answer_tuple) + 1):
               self.data.append({
                   "question_num": i, "answers": self.answer_tuple[i - 1]
               })
               print(self.data)

           # Displaying the Graph
           self.mood_tracker.figure_plot.set_ylabel("Mood Spectrum") # y-axis label
           self.mood_tracker.figure_plot.set_xlabel("Question Number") # x-axis label

           self.data_frame = pd.DataFrame(self.data) # Pass the data array
           self.mood_tracker.figure_plot.clear() # Clear any previous graph or data drawn
           self.data_frame.plot(x="question_num", y="answers", ax=self.mood_tracker.figure_plot,
                                legend=False, color="grey")
           self.mood_tracker.line_graph.draw() # Draw graph

           self.mood_tracker.daily_questions.configure(state="disabled", text="Submitted!") # Disable button and change text to submitted
           self.form.destroy() # Destroy form window

    #AI Methods
    def send_message(self):
        global yi # Relevant y coordinate
        question = self.AI_page.user_entry.get() # Get user input from entry widget
        # Show input as a displayed message in the frame
        self.AI_page.userlabel = ctk.CTkLabel(self.AI_page,
                                              text=">YOU" + "  "+ question,
                                              font=("Times New Roman", 10),
                                              fg_color="white",
                                              corner_radius=5,
                                              wraplength=550,
                                              text_color="black")
        self.AI_page.userlabel.place(x=10,y=yi) # Place the user input
        self.AI_page.user_entry.delete(0, ctk.END) # Delete the user input from entry widget
        yi = yi + 60 # Increment the yi variable
        count = True # Boolean variable that will be used to keep AI agent running
        # Connect to the API for the AI
        client = anthropic.Anthropic(
            base_url='http://localhost:11434',
            api_key='ollama',
        )

        while count == True: # To keep the AI running
            # Pass the data to the AI and initiate process to answer
            with client.messages.stream(
                    model='qwen2.5:3b',
                    max_tokens=500,
                    messages=[{'role': 'user', 'content': question},
                              {'role': 'system',
                               'content': 'Act like a therapist,never mention that you have no feelings or are an AI,and your name is Jarvis,and provide short answers'

                              }]
            ) as stream: # Since stream is true this will show the text as it is writing
                # Display AI answer as a label
                self.AI_page.AIlabel = ctk.CTkLabel(self.AI_page, text="",
                                                   font=("Times New Roman", 10), text_color="black",
                                                   anchor="nw", wraplength=550, fg_color="white",
                                                   corner_radius=5)
                self.AI_page.AIlabel.place(x=10, y=yi)
                output = " " # Output variable needed to store the full answer and keep incrementing
                for text in stream.text_stream:
                    output = output + text
                    self.AI_page.AIlabel.configure(text=output)
                count = False # Stop AI from running
                yi = yi + 60 # Increment y coordinate again



    def init_thread(self):
        self.thread = threading.Thread(target=self.send_message)
        self.thread.start()

    # For showing user details
    def user_show(self):
        # User details
        self.userframe = Userframe(self)
        self.userframe.place(x=5,y=50)

        self.userframe.check_history.configure(command=self.initiate_history)
        self.userdetails.user_button.configure(command=self.user_destroy)

    def user_destroy(self):
        self.userframe.place_forget()
        self.userdetails.user_button.configure(command=self.user_show)

    def initiate_history(self):
        self.history = history_window(self)

    # Login Window
    def login_access(self):
        self.wanted_username = self.login_window.logusername_entry.get() # Get Login username, will explain why later
        con = sqlite3.connect("clients_db.db") # Make connection to database
        cursor = con.cursor()
        # Execute SELECT command
        cursor.execute("SELECT * FROM clients WHERE Username = :Username AND Password = :Password",
                       {
                           'Username': self.login_window.logusername_entry.get(),
                           'Password': self.login_window.logpassword_entry.get()

                       }

                       )

        self.login_window.logusername_entry.delete(0, ctk.END) # Delete login username from entry
        self.login_window.logpassword_entry.delete(0, ctk.END) # Delete login password from entry

        user = cursor.fetchone() # Fetch user details from database
        con.commit()
        con.close()

        if user: # If user exists
            messagebox.showinfo(title="Succesful", message="Login successful")
            self.login_window.LOGGED=True
            self.load_details()
            self.login_window.withdraw()

        else:
            messagebox.showerror(title="Login Invalid", message="Username or password are invalid")

    def load_details(self):
        con = sqlite3.connect("clients_db.db") # Connection made to database
        cursor = con.cursor()

        # Initiate select command
        cursor.execute("SELECT question_id,choiceValue FROM moodInfo WHERE Username = :Username ",
        { "Username":self.wanted_username

        })
        rows = cursor.fetchall() # The user graph details
        con.commit()
        con.close()

        # Important if statement
        if len(rows)==0: # If there is no data
            pass # Do nothing

        else:
            # Draw line again
            self.df = pd.DataFrame(rows, columns=['question_id','choiceValue']) # Create DataFrame
            # Plot graph
            self.df.plot(
                x="question_id",
                y="choiceValue",
                kind="line",
                ax=self.mood_tracker.figure_plot,
                legend=False
            )
            self.mood_tracker.line_graph.draw()
            self.mood_tracker.daily_questions.configure(state="disabled", text="Submitted!")

    def new_chat(self):
        self.temp = AIPage(self) # New AI Page created
        self.AI_page = self.temp # Make it the new AI page
        self.category_pages[0] = self.AI_page # Set it in the 0 index array
        self.category_pages[0].place(x=255, y=43) # Place the page


if __name__ == "__main__":
    app = MAINApp()
    app.mainloop()




