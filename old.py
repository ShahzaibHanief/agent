


import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk() 
root.title("Lock App")
root.geometry("500x400")

header = tk.Frame(root, bg="blue", height=60)
header.pack(fill="x")

# height fix
header.pack_propagate(False)

# grid config
header.grid_columnconfigure(0, weight=1)
header.grid_columnconfigure(1, weight=1)
header.grid_columnconfigure(2, weight=1)

# ✅ row height fix
header.grid_rowconfigure(0, minsize=80)

# Title
title = tk.Label(header, text="File Lock Setup",
                 bg="blue", fg="white",
                 font="Arial 16 bold")
title.grid(row=0, column=1)

# Close button
close_btn = tk.Button(header, text="X",
                      font="Arial 16 bold",
                      fg="white", bg="blue",
                      border=0, relief="flat",
                      highlightthickness=0,
                      cursor="hand2",
                      command=root.destroy)
close_btn.grid(row=0, column=2, sticky="e", padx=10)

tk.Label(root, text="Select Files to Lock with Password:",
         font="Arial 16 bold", fg="#002B58").pack(pady=10)

tk.Label(root, text="Choose the file types you want to protect",
         fg="gray").pack()

# ✅ Scrollable Container (FIXED CENTER WAY)
container = tk.Frame(root)
container.pack(fill="both", expand=True)

canvas = tk.Canvas(container)
scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas)

window_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

def resize_frame(event):
    canvas.itemconfig(window_id, width=event.width)

canvas.bind("<Configure>", resize_frame)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ✅ CENTER WRAPPER (MAIN FIX)
center_wrapper = tk.Frame(scrollable_frame)
center_wrapper.pack(fill="both", expand=True)

main_Frame = tk.Frame(center_wrapper)
main_Frame.pack(pady=20)  # stays centered automatically

def load_image(path):
    try:
        img = Image.open(path)
        img = img.resize((60, 60))
        return ImageTk.PhotoImage(img)
    except:
        return None

doc = load_image("documents.jpg")
photo = load_image("photos.jpg")
video = load_image("video.jpg")
music = load_image("music.jpg")
folder = load_image("folder.jpg")

# function of box
def create_box(parent, img, text, row, col, var):
    box = tk.Frame(parent, bd=1, relief="solid", padx=20, pady=20)
    box.grid(row=row, column=col, padx=10, pady=10)
    chk = tk.Checkbutton(box, variable=var)
    chk.pack(anchor="nw")
    if img:
        tk.Label(box, image=img).pack()
        box.image = img
    else:
        tk.Label(box, text="No Image", fg="red").pack()
    tk.Label(box, text=text).pack()

doc_var = tk.IntVar()
photo_var = tk.IntVar()
video_var = tk.IntVar()
music_var = tk.IntVar()
folder_var = tk.IntVar()

# Top 4 boxes
create_box(main_Frame, doc, "Documents", 0, 0, doc_var)
create_box(main_Frame, photo, "Photos", 0, 1, photo_var)
create_box(main_Frame, video, "Videos", 1, 0, video_var)
create_box(main_Frame, music, "Music", 1, 1, music_var)

# Center columns
main_Frame.grid_columnconfigure(0, weight=1)
main_Frame.grid_columnconfigure(1, weight=1)

# Centered folder box
folder_box = tk.Frame(main_Frame, bd=1, relief="solid", padx=20, pady=20)
folder_box.grid(row=2, column=0, columnspan=2, pady=10)

chk = tk.Checkbutton(folder_box, variable=folder_var)
chk.pack(anchor="nw")

if folder:
    tk.Label(folder_box, image=folder).pack()
    folder_box.image = folder
else:
    tk.Label(folder_box, text="No Image", fg="red").pack()

tk.Label(folder_box, text="other_folder").pack()

# Next Button
tk.Button(main_Frame, text="🔒🔑  Next", bg="#FCDC26", fg="blue",
          command=lambda: show_selection(),
          font="Arial 12 bold").grid(row=3, column=0, columnspan=2, pady=20)

def show_selection():
    selected = []
    if doc_var.get() == 1:
        selected.append("Documents")
    if photo_var.get() == 1:
        selected.append("Photos")
    if video_var.get() == 1:
        selected.append("Videos")
    if music_var.get() == 1:
        selected.append("Music")
    if folder_var.get() == 1:
        selected.append("Other Files")

    if selected:
        print("Selected:", selected)
    else:
        print("Nothing selected")

# Mouse scroll
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Footer
footer = tk.Frame(root, bg="lightgray", height=60)
footer.pack(fill="x", side="bottom")

root.mainloop()