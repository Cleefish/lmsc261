import customtkinter as ctk
import requests

# SEARCH, CLEAR, AND EXAMPLE
def search():
    song_title = song_entry.get().strip()
    results_box.delete("1.0", "end")

    if song_title == "":
        results_box.insert("end", "Please enter a jazz standard.")
        return 

    params = {
        "term": song_title,
        "country": "US",
        "media": "music",
        "entity": "song",
        "limit": 10
    }

    try:
        response = requests.get(
            "https://itunes.apple.com/search",
            params=params,
            timeout=5
        )

        if response.status_code != 200:
            results_box.insert("end", "Sorry, please try again.")
            return

        data = response.json()
        tracks = data.get("results", [])

    except requests.exceptions.RequestException:
        results_box.insert("end", "Sorry, something is wrong!")
        return

    count = 0

    for track in tracks:
        track_title = track.get("trackName", "")

        if track_title.lower() == song_title.lower():
            artist = track.get("artistName", "Unknown Artist")
            album = track.get("collectionName", "Unknown Album")
            release_date = track.get("releaseDate", "Unknown Date")
            year = release_date[:4]

            if year == "":
                year = "Unknown Year"

            results_box.insert("end", f"{artist} · {album} · {year}\n")

            count = count + 1

            if count == 10:
                break

        if count == 0:
            results_box.insert("end", "Sorry, nothing found!")

def clear():
    song_entry.delete(0, "end")
    results_box.delete("1.0", "end")

def try_example():
    song_entry.delete(0, "end")
    song_entry.insert(0, "Body and Soul")

# UI DESIGN STUFF
navy = "#062E42"
cream = "#F5E6CD"
amber = "#FFB500"
blue = "#194C63"
ui_font = "Gill Sans"

root = ctk.CTk(fg_color = navy)
root.title("Jazz Standard Finder")
root.geometry("420x620")
root.minsize(360, 520)

title_label = ctk.CTkLabel(
    root, text = "Jazz Standard Finder",
    font = (ui_font, 30),
    text_color = cream
)
title_label.pack(pady = (24, 12))

results_label = ctk.CTkLabel(
    root, text = "Artist · Album · Year",
    font = (ui_font, 18),
    text_color = cream
)
results_label.pack(anchor = "w", padx = 22)

results_box = ctk.CTkTextbox(
    root, font = (ui_font, 20),
    fg_color = cream,
    text_color = navy,
    corner_radius = 0,
    border_width = 0,
    wrap = "word"
)
results_box.pack(
    fill = "both",
    expand = True,
    padx = 22, pady = (4, 16)
)

song_entry = ctk.CTkEntry(
    root, placeholder_text = "Enter a jazz standard: ",
    font = (ui_font, 20),
    fg_color = cream,
    text_color = navy,
    placeholder_text_color = "#665E6D",
    height = 40,
    corner_radius = 0,
    border_width = 0
)
song_entry.pack(fill = "x", padx = 22, pady = (0, 12))

buttons = ctk.CTkFrame(root, fg_color = "transparent")
buttons.pack(pady = (0, 18))

search_button = ctk.CTkButton(
    buttons, text = "Search",
    command = search,
    width = 100, height = 36, corner_radius = 0,
    font = (ui_font, 20),
    fg_color = amber,
    hover_color = "#E6A000",
    text_color = navy
)
search_button.grid(row = 0, column = 0, padx = 4)

clear_button = ctk.CTkButton(
    buttons, text = "Clear", command = clear,
    width = 100, height = 36, corner_radius = 0,
    font = (ui_font, 20),fg_color = blue, hover_color = "#24617A", text_color = cream
)
clear_button.grid(row = 0, column = 1, padx = 4)

example_button = ctk.CTkButton(
    buttons, text = "Example", command = try_example,
    width = 100, height = 36, corner_radius = 0,
    font = (ui_font, 20), fg_color = blue, hover_color = "#24617A", text_color = cream
)
example_button.grid(row = 0, column = 2, padx = 4)

root.mainloop()