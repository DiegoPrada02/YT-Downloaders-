from pytube import YouTube
import customtkinter as tk
import tkinter
import os
from pathlib import Path


TYPE = 0 

def startdownload():
    try:
        ytlink = link.get()
        yt = YouTube(ytlink, on_progress_callback=on_progress)
        if type == 1:
            video = yt.streams.get_audio_only()
            video.title.replace(video.title, video.title + '[Audio Only]')
            video = yt.streams.get_highest_resolution()
        else:
            video = yt.streams.get_highest_resolution()
        path_to_download = str(os.path.join(Path.home(), 'Downloads'))
        yttitle.configure(text=video.title)
        video.download(path_to_download)
    except Exception as e:
        note.configure(text = str(e), text_color='red')
        return 
    note.configure(text = "Video Downloaded Correctly", text_color='green')
    other = tk.CTkToplevel()
    other.geometry("1000x600")
    other.title("Download Complete")


def on_progress(stream, chunk, bytes_remaining):
    total_size = stream.filesize
    bites_downloaded = total_size - bytes_remaining
    percentage_of_completion = bites_downloaded / total_size * 100
    per = str(int(percentage_of_completion))
    progressP.configure(text= per + "%")
    progressP.update()
    progressPBar.set(float(percentage_of_completion)/100)









tk.set_appearance_mode("System")
tk.set_default_color_theme("blue")

app = tk.CTk()
app.geometry("1000x600")


#TITLE
app.title("YouTube Downloader")

title = tk.CTkLabel(app, text="YouTube Downloader", font=("Arial", 40, "bold"))
title.pack(side=tk.TOP, padx=10, pady=10)

# FIRST LABEL

enter = tk.CTkLabel(app, text="Enter YouTube Link:", font=("Arial", 25, "bold"))
enter.pack(side=tk.TOP, padx=10, pady=10)

url = tkinter.StringVar()

link = tk.CTkEntry(app, width = 600, height=50, textvariable=url)
link.pack()

yttitle = tk.CTkLabel(app, text='', font=('Arial', 15, 'italic'), text_color='orange')
yttitle.pack(side = tk.TOP, padx=10, pady=10)

# MP4 OR MP3 SELECTOR

def combobox_callback(choice):
    if str(choice) == "Video":
        TYPE = 0
    else:
        TYPE = 1



combobox = tk.CTkComboBox(app, values=["Video", "Audio Only"], font = ("Arial", 15, "bold"),
                                     command=combobox_callback, width=150, state='readonly', justify='center', corner_radius=5)
combobox.pack()

#PROGRESS BAR
progressP = tk.CTkLabel(app, text='0%', font=('Arial', 15, 'bold'), text_color='lightblue')
progressP.pack(side=tk.TOP)

progressPBar = tk.CTkProgressBar(app, width = 600)
progressPBar.set(0)
progressPBar.pack(side=tk.TOP, padx=10, pady=10)

# NOTES
note = tk.CTkLabel(app, text='', font=('Arial', 15))
note.pack(side=tk.BOTTOM, padx=10, pady=10)

#Download Button
download = tk.CTkButton(app, text="Download", command=startdownload)
download.pack(side = tk.BOTTOM, padx=10, pady=10)









app.mainloop()


