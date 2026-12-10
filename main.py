import random
import tkinter as tk

from PIL import Image, ImageTk

count = 0
lovebombs = [
    "Meow",
    "Hehehe, that tickles!",
    "CAN I HAVE MORE PETS PWESE",
    "You might be my fav human :3",
    "STOP IT!(Don't actually stop.)",
    "I want kisses",
    "Your hands are so hot",
    "As you should",
    "WORSHIP ME HOOMAN",
    "I'm eepy meow",
]


def pet():
    loveshot = random.choice(lovebombs)
    message.configure(text=loveshot)
    global count
    count += 1
    counter_label.configure(text=f"Pets : {count}")


root = tk.Tk()

BGPINK = "#FFC0CB"
pet1 = Image.open("assets/idle.png")
pet1 = pet1.resize((120, 120), Image.Resampling.LANCZOS)
pet1_model = ImageTk.PhotoImage(pet1)

root.title("Smol")
root.geometry("300x300")
root.configure(bg=BGPINK)
root.resizable(False, False)
root.attributes("-topmost", True)

# Models
model = tk.Label(root, image=pet1_model, bg=BGPINK)
model.pack()
model.pet1 = pet1_model

# Widget 1
message = tk.Label(
    root,
    text="THIS IS ME >:(",
    font=("Arial", 18),
    bg=BGPINK,
    fg="black",
    wraplength=270,
    justify="center",
)
message.pack(pady=10)


# counter Label
counter_label = tk.Label(root, text="Pets: 0", bg=BGPINK, font=("Arial", 12))
counter_label.pack(pady=5)


# Button 1
button = tk.Button(root, text="Pet me!", command=pet)
button.pack(pady=5)
root.mainloop()
