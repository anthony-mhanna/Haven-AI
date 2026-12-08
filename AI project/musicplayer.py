# Main Libraries
import customtkinter as ctk
import tkinter as tk

# Library for music
from PIL import Image
import pygame

pygame.mixer.init()


class MP3(ctk.CTkToplevel):
    def __init__(self,master):
        super().__init__(master)

        self.title("Mp3 Player")
        self.geometry("300x200")
        self.resizable(False, False)

        # Songlist and songs added
        self.Songlist = tk.Listbox(self, bg="#AAB3B4", fg="black", width=50, height=13) # Create Listbox
        self.Songlist.pack() # Pack it in toplevel window
        # Add Songlist Attributes
        self.Songlist.insert(0, "9 - Dean Blunt and Panda Bear")
        self.Songlist.insert(0, "What You Heard - Sonder")
        self.Songlist.insert(0, "Flawed Mangoes - Swimming")
        self.Songlist.insert(0, "Dumbledore's Farewell - Nicholas Hopper")
        self.Songlist.insert(0, "Shutting down Graces lab")
        self.Songlist.insert(0, "No Scrubs - TLC")
        self.Songlist.insert(0, "Time - Hans Zimmer")
        self.Songlist.insert(0,"Last Son - David Fleming")

        # Buttons to play and stop music
        img_play = ctk.CTkImage(light_image=Image.open("playbutton.png"),size=(30,30)) # Image for play button
        img_stop = ctk.CTkImage(light_image=Image.open("Stopbu.png"),size=(34,34)) # Image for stop button

        self.play_button = ctk.CTkButton(self,
                                         image=img_play,
                                         fg_color="#242424",
                                         text="",
                                         hover_color="#242424",
                                         corner_radius=0,
                                         width=1,height=1,
                                         command=self.play_music)
        self.play_button.image = img_play
        self.play_button.place(x=100, y=155)

        self.stop_button = ctk.CTkButton(self,
                                         image=img_stop,
                                         fg_color="#242424",
                                         text="",
                                         hover_color="#242424",
                                         corner_radius=0,
                                         width=1,height=1,
                                         command=self.stop_music)
        self.stop_button.image = img_stop
        self.stop_button.place(x=150, y=152)


    # Play and Stop Methods
    def play_music(self):
        song = self.Songlist.get(tk.ACTIVE) # Check which element is active which happens when it is pressed
        song = f"C:/Users/antho/OneDrive/Anthony files/Cs project/music/{song}.mp3" # Search in my music directory
        pygame.mixer.music.load(song) # Load song
        pygame.mixer.music.play(loops=0) # Play it once hence 0 loops

    def stop_music(self):
        pygame.mixer.music.stop() # Stop Music Played
        self.Songlist.selection_clear(tk.ACTIVE) # Clear active song