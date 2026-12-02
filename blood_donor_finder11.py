# Blood Donor Finder
# Group 20 - Course Project

from tkinter import *

groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

# list of donors, each donor is a dictionary
donors = [
    {"name": "Arjun Menon", "age": 24, "group": "B+", "phone": "9847012345", "city": "Kochi"},
    {"name": "Fathima Rasheed", "age": 31, "group": "O+", "phone": "9446123456", "city": "Kozhikode"},
    {"name": "Rahul Nair", "age": 28, "group": "B-", "phone": "9895234567", "city": "Kochi"},
    {"name": "Sneha Thomas", "age": 22, "group": "A+", "phone": "9745345678", "city": "Thrissur"},
    {"name": "Vishnu Prasad", "age": 35, "group": "O-", "phone": "9633456789", "city": "Kochi"},
    {"name": "Anjali Krishnan", "age": 27, "group": "AB+", "phone": "9562567890", "city": "Kottayam"},
    {"name": "Nikhil Joseph", "age": 40, "group": "O+", "phone": "9387678901", "city": "Kochi"},
    {"name": "Meera Suresh", "age": 19, "group": "A-", "phone": "9020789012", "city": "Thrissur"},
]


# groups that can give blood to the patient
def can_donate(patient):
    if patient == "O-":
        return ["O-"]
    elif patient == "O+":
        return ["O+", "O-"]
    elif patient == "A-":
        return ["A-", "O-"]
    elif patient == "A+":
        return ["A+", "A-", "O+", "O-"]
    elif patient == "B-":
        return ["B-", "O-"]
    elif patient == "B+":
        return ["B+", "B-", "O+", "O-"]
    elif patient == "AB-":
        return ["AB-", "A-", "B-", "O-"]
    else:
        return groups  # AB+ can take from all


# print one message in the output box
def show(msg):
    output.delete("1.0", END)
    output.insert(END, msg)


# print a list of donors in the output box
def show_list(lst):
    output.delete("1.0", END)
    if len(lst) == 0:
        output.insert(END, "No donors found")
        return
    output.insert(END, "Name                Age   Group   Phone        City\n")
    output.insert(END, "-" * 62 + "\n")
    for d in lst:
        line = d["name"].ljust(20) + str(d["age"]).ljust(6) + d["group"].ljust(8) + d["phone"].ljust(13) + d["city"]
        output.insert(END, line + "\n")
    output.insert(END, "\nTotal: " + str(len(lst)))


# check the input and add donor
def add_donor():
    name = e_name.get().strip()
    age = e_age.get().strip()
    group = e_group.get().strip().upper()
    phone = e_phone.get().strip()
    city = e_city.get().strip().title()

    if name == "" or age == "" or group == "" or phone == "" or city == "":
        show("Error: fill all the fields")
    elif not age.isdigit():
        show("Error: age should be a number")
    elif int(age) < 18 or int(age) > 65:
        show("Error: age must be between 18 and 65")
    elif group not in groups:
        show("Error: blood group should be one of\n" + ", ".join(groups))
    elif not phone.isdigit() or len(phone) != 10:
        show("Error: phone number must have 10 digits")
    else:
        # check if phone is already there
        found = False
        for d in donors:
            if d["phone"] == phone:
                found = True
        if found:
            show("Error: this phone number is already registered")
        else:
            donors.append({"name": name, "age": int(age), "group": group, "phone": phone, "city": city})
            show("Donor " + name + " added successfully\nTotal donors: " + str(len(donors)))
            clear()


# find donors by group and city
def search():
    group = e_group.get().strip().upper()
    city = e_city.get().strip().lower()

    if group not in groups:
        show("Error: enter a valid blood group to search")
        return

    # exact group or compatible groups also
    if comp.get() == 1:
        allowed = can_donate(group)
    else:
        allowed = [group]

    result = []
    for d in donors:
        if d["group"] in allowed:
            if city == "" or d["city"].lower() == city:
                result.append(d)
    show_list(result)


# show every donor
def show_all():
    show_list(donors)


# empty the boxes
def clear():
    e_name.delete(0, END)
    e_age.delete(0, END)
    e_group.delete(0, END)
    e_phone.delete(0, END)
    e_city.delete(0, END)


# ---------- GUI ----------
win = Tk()
win.title("Blood Donor Finder")

Label(win, text="BLOOD DONOR FINDER", font=("Arial", 16, "bold"), fg="red").grid(row=0, column=0, columnspan=4, pady=10)

Label(win, text="Name").grid(row=1, column=0, sticky=W, padx=10)
e_name = Entry(win, width=25)
e_name.grid(row=1, column=1)

Label(win, text="Age").grid(row=2, column=0, sticky=W, padx=10)
e_age = Entry(win, width=25)
e_age.grid(row=2, column=1)

Label(win, text="Blood Group").grid(row=3, column=0, sticky=W, padx=10)
e_group = Entry(win, width=25)
e_group.grid(row=3, column=1)

Label(win, text="Phone").grid(row=4, column=0, sticky=W, padx=10)
e_phone = Entry(win, width=25)
e_phone.grid(row=4, column=1)

Label(win, text="City").grid(row=5, column=0, sticky=W, padx=10)
e_city = Entry(win, width=25)
e_city.grid(row=5, column=1)

comp = IntVar()
Checkbutton(win, text="Include compatible groups in search", variable=comp).grid(row=6, column=0, columnspan=2, sticky=W, padx=10)

Button(win, text="Add Donor", width=12, command=add_donor).grid(row=1, column=2, padx=10)
Button(win, text="Search", width=12, command=search).grid(row=2, column=2)
Button(win, text="Show All", width=12, command=show_all).grid(row=3, column=2)
Button(win, text="Clear", width=12, command=clear).grid(row=4, column=2)

output = Text(win, width=70, height=14, font=("Courier", 10))
output.grid(row=7, column=0, columnspan=4, padx=10, pady=10)

show_all()
win.mainloop()
