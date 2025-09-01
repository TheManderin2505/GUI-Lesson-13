from tkinter import *
from gtts import gTTS
import os


root = Tk()
root.geometry("500x500")

def sound():
    language = "en"     #

    spch = gTTS(text = entry_A.get(),lang = language,slow = False)      #

    spch.save("audio.wav")

    os.system("audio.wav")




frame_T = Frame(root,bg = "light grey",height = "200")
frame_T.pack(fill=X)

label_1 = Label(frame_T, text = "Text To Speach",font = "bold,20",bg = "light grey")
label_1.place(x=193,y=80)

frame_B = Frame(root, bg = "light blue", height = "300")
frame_B.pack(fill=X)

entry_A = Entry(frame_B)
entry_A.place(x= 190, y = 40)

button_B = Button(frame_B, text = "Enter",bg = "green",bd = 0,width = 30, command = sound)
button_B.place(x= 160, y =100)

root.mainloop()