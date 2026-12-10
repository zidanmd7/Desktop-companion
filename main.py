import random
import tkinter as tk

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


root.title("Smol")
root.geometry("300x300")
root.configure(bg=BGPINK)
root.resizable(False, False)
root.attributes("-topmost", True)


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
counter_label.pack(pady=50)


# Button 1
button = tk.Button(root, text="Pet me!", command=pet)
button.pack(pady=20)
root.mainloop()
