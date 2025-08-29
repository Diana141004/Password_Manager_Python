from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers
    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_data():
    website = website_entry.get()
    email = email_entry.get()
    psw = password_entry.get()
    new_data = {website: {
        "email":email,
        "password": psw,
    }
    }

    if website == "" or psw == "":
        messagebox.showinfo(title="Oops", message="Please don't leave any fields empty!")
    else:
             try:
                with open("password_data.json", "r") as data_file:
                    #Reading old data
                    data = json.load(data_file) #json format -> dictionary
                    #Updating old data with new data
                    data.update(new_data)
             except FileNotFoundError:
                 with open("password_data.json", "w") as data_file:
                     json.dump(new_data,data_file,indent=4)
             else:
                 with open("password_data.json", "w") as data_file:
                      # Saving updated data
                     json.dump(data, data_file, indent=4)

             password_entry.delete(0,END)
             website_entry.delete(0,END)

def search_website():
    web = website_entry.get()
    if web == "" :
        messagebox.showinfo(title="Oops", message="No website name inserted.")
    else :
        try:
            with open("password_data.json", "r") as data_file:
                data_dic = json.load(data_file)
        except FileNotFoundError:
            messagebox.showinfo(title="Error", message="No Data File Found")
        else:
            try:
                email = data_dic[web]["email"]
            except KeyError:
                messagebox.showinfo(title="Error", message="There is no account associated with this website.")
            else:
                password = data_dic[web]["password"]
                messagebox.showinfo(title=f"{web}", message=f"Email: {email}\nPassword: {password}")


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20,pady=20)

canvas = Canvas(width=200, height=200)
logo_image = PhotoImage(file = "logo.png")
canvas.create_image(100,100,image=logo_image)
canvas.grid(column= 1,row=0)

# Labels
website_text = Label(text="Website:")
website_text.grid(column=0,row=1)

email_text = Label(text="Email/Username:")
email_text.grid(column=0,row=2)


password_text = Label(text="Password:")
password_text.grid(column=0,row=3,sticky=EW)

# Entries
website_entry = Entry(width=26)
website_entry.grid(column=1, row=1,sticky=EW)
website_entry.focus()

password_entry = Entry(width=26)
password_entry.grid(column=1, row=3,sticky=EW)

email_entry = Entry(width=40)
email_entry.grid(column=1, columnspan=2,row=2,sticky=EW)
email_entry.insert(0,"d.m.diana1410@gmail.com")

# Buttons
password_button= Button(text="Generate Password",width=15,command = generate_password)
password_button.grid(column=2, row = 3,sticky=EW)

add_button = Button(text="add",width=38,command = save_data)
add_button.grid(column=1, columnspan=2,row=4,sticky=EW)

search_button = Button(text="Search", width=15,command=search_website)
search_button.grid(column=2,row=1,sticky=EW)


window.mainloop()
