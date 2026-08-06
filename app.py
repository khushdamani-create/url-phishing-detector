import customtkinter as ctk
from urlChecker import check_url, accuracy

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("URL Phishing Detector")
app.geometry("600x350")

title = ctk.CTkLabel(
    app,
    text = "URL Phishing Detector",
    font = ("Helvetica", 24, "bold"),
)
title.pack(pady=(20,10))

instruction = ctk.CTkLabel(
    app,
    text="Enter a URL: "
)
instruction.pack()

entry = ctk.CTkEntry(
    app,
    width=450,
    placeholder_text="https://example.com"
)
entry.pack(pady=10)

progress = ctk.CTkProgressBar(app, width=450)
progress.pack(pady=10)
progress.set(0)

result = ctk.CTkLabel(
    app,
    text="Waiting for a URL...",
    font=("Helvetica", 18)
)
result.pack(pady=15)

accuracy_label = ctk.CTkLabel(
    app,
    text=f"Model Accuracy: {accuracy:.2%}"
)
accuracy_label.pack()

def analyse():

    url = entry.get().strip()

    if url == "":
        result.configure(
            text="Please enter a URL.",
            text_color="orange"
        )
        return

    progress.set(0)

    # Update progress while working
    app.update()

    progress.set(0.3)
    app.update()

    prediction = check_url(url)

    progress.set(0.7)
    app.update()

    if prediction == "SAFE":
        result.configure(
            text="SAFE",
            text_color="green"
        )
    else:
        result.configure(
            text="SUSPICIOUS",
            text_color="red"
        )

    progress.set(1)

button = ctk.CTkButton(
    app,
    text="Check URL",
    command=analyse
)
button.pack(pady=15)

entry.bind("<Return>", lambda event: analyse())
app.mainloop()