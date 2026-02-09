# ---------------------------- PASSWORD GENERATOR ------------------------------- #
import random
import string
import tkinter as tk
from tkinter import messagebox


lower_case_letters = string.ascii_lowercase
upper_case_letters = string.ascii_uppercase
numbers = string.digits
special_char = string.punctuation
all_characters = lower_case_letters + upper_case_letters + special_char + numbers


def password_generator():
    password = ""
    upper_case_check = False
    lower_case_check = False
    number_check = False
    special_char_check = False
    password_is_correct =False
    while not password_is_correct:
        for letter in range(random.randint(8, 20)):
            password += random.choice(all_characters)
        for char in password:
            if char in upper_case_letters:
                upper_case_check = True
            elif char in lower_case_letters:
                lower_case_check= True
            elif char in numbers:
                number_check = True
            elif char in special_char:
                special_char_check = True

        if (upper_case_check is True and lower_case_check is True and number_check is True and special_char_check
                is True):
            password_is_correct = True

    password_entry.insert(0, string=password)
    window.clipboard_clear()
    window.clipboard_append(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    data_saved_format = f"{website_entry.get()} | {email_entry.get()} | {password_entry.get()}\n"
    if website_entry.get() == "" or email_entry.get() == "" or password_entry.get() == "":
        messagebox.showinfo("Oops", "Please don't leave any field empty")
    else:
        good_data_entry = messagebox.askyesno(f"{website_entry}", f"Email: {email_entry.get()}\nPassword:"
                                                f" {password_entry.get()}\nis this ok?")
        if good_data_entry:
            with open("data.txt", mode="a") as data_file:
                data_file.write(data_saved_format)
            website_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)
        else:
            pass



# ---------------------------- UI SETUP ------------------------------- #
window = tk.Tk()
window.title("Password Generator")
window.config(padx=50, pady=50)


canvas = tk.Canvas(width=200, height=200)
image = tk.PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=image)
canvas.grid(column=1, row=0)

website_label = tk.Label(text="Website:")
website_label.grid(column=0, row=1)

email_label = tk.Label(text="Email/Username:")
email_label.grid(column=0, row=2)

password_label = tk.Label(text="Password")
password_label.grid(column=0, row=3)

website_entry = tk.Entry(width=35)
website_entry.grid(column=1, row=1, sticky="ew", columnspan=2)

email_entry = tk.Entry(width=35)
email_entry.grid(column=1, row=2, sticky="ew", columnspan=2)

password_entry = tk.Entry(width=21)
password_entry.grid(column=1, row=3, sticky="ew")

generate_button = tk.Button(text="Generate Password", command=password_generator)
generate_button.grid(column=2, row=3)

add_button = tk.Button(text="Add",width=36, command=save_password)
add_button.grid(column=1, row=4, sticky="ew", columnspan=2)


window.mainloop()
