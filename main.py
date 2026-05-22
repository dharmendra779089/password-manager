# =========================================================
#                        IMPORTS
# =========================================================

# Import everything from tkinter
from tkinter import *

# Import popup message boxes
from tkinter import messagebox

# Import json module
import json


# =========================================================
#               PASSWORD GENERATOR FUNCTION
# =========================================================

def generate_password():
    """
    Generates a sample password automatically
    """

    # Sample password
    password = "A1b2C3d4!"

    # Remove old password
    password_entry.delete(0, END)

    # Insert new password
    password_entry.insert(0, password)


# =========================================================
#                  SAVE PASSWORD FUNCTION
# =========================================================

def save_password():
    """
    Saves website, email and password into JSON file
    """

    # Get values from entry fields
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    # -----------------------------------------------------
    # Create dictionary
    # -----------------------------------------------------

    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }

    # -----------------------------------------------------
    # Check empty fields
    # -----------------------------------------------------

    if len(website) == 0 or len(password) == 0:

        # Show warning popup
        messagebox.showwarning(
            title="Oops",
            message="Please don't leave fields empty!"
        )

    else:

        # -------------------------------------------------
        # Ask confirmation before saving
        # -------------------------------------------------

        is_ok = messagebox.askokcancel(
            title="Confirm",
            message=f"Website: {website}"
                    f"\nEmail: {email}"
                    f"\nPassword: {password}"
                    f"\n\nSave this data?"
        )

        # -------------------------------------------------
        # Save if user clicks OK
        # -------------------------------------------------

        if is_ok:

            try:

                # Open JSON file
                with open("data.json", "r") as data_file:

                    # Read old data
                    data = json.load(data_file)

            except FileNotFoundError:

                # Create file if not found
                with open("data.json", "w") as data_file:

                    json.dump(
                        new_data,
                        data_file,
                        indent=4
                    )

            else:

                # Update old data
                data.update(new_data)

                # Save updated data
                with open("data.json", "w") as data_file:

                    json.dump(
                        data,
                        data_file,
                        indent=4
                    )

            finally:

                # Clear website field
                website_entry.delete(0, END)

                # Clear password field
                password_entry.delete(0, END)

                # Put cursor back
                website_entry.focus()


# =========================================================
#                    SEARCH FUNCTION
# =========================================================

def search_password():
    """
    Searches saved website credentials
    """

    # Get website name
    website = website_entry.get()

    try:

        # Open JSON file
        with open("data.json", "r") as data_file:

            # Load JSON data
            data = json.load(data_file)

    except FileNotFoundError:

        # Show popup if file missing
        messagebox.showerror(
            title="Error",
            message="No data file found!"
        )

    else:

        # -------------------------------------------------
        # Check if website exists
        # -------------------------------------------------

        if website in data:

            # Get email
            email = data[website]["email"]

            # Get password
            password = data[website]["password"]

            # Show credentials
            messagebox.showinfo(
                title=website,
                message=f"Email: {email}"
                        f"\nPassword: {password}"
            )

        else:

            # Show error if website not found
            messagebox.showerror(
                title="Not Found",
                message=f"No details for {website} exists."
            )


# =========================================================
#                    WINDOW SETUP
# =========================================================

# Create main window
window = Tk()

# Window title
window.title("Password Manager")

# Window size
window.geometry("750x600")

# Window padding
window.config(
    padx=75,
    pady=75
)


# =========================================================
#                    FONT SETTINGS
# =========================================================

LABEL_FONT = ("Arial", 12)
BUTTON_FONT = ("Arial", 11)
ENTRY_FONT = ("Arial", 11)


# =========================================================
#                    CANVAS SETUP
# =========================================================

# Create canvas
canvas = Canvas(
    width=300,
    height=300,
    highlightthickness=0
)

# Load logo image
logo_img = PhotoImage(file="logo.png")

# Add image
canvas.create_image(
    150,
    150,
    image=logo_img
)

# Place canvas
canvas.grid(
    column=1,
    row=0,
    pady=10
)


# =========================================================
#                        LABELS
# =========================================================

# Website label
website_label = Label(
    text="Website:",
    font=LABEL_FONT
)

website_label.grid(
    column=0,
    row=1,
    sticky="e",
    pady=10
)

# Email label
email_label = Label(
    text="Email/Username:",
    font=LABEL_FONT
)

email_label.grid(
    column=0,
    row=2,
    sticky="e",
    pady=10
)

# Password label
password_label = Label(
    text="Password:",
    font=LABEL_FONT
)

password_label.grid(
    column=0,
    row=3,
    sticky="e",
    pady=10
)


# =========================================================
#                  WEBSITE FRAME
# =========================================================

# Frame keeps website entry and search button together
website_frame = Frame(window)

website_frame.grid(
    column=1,
    row=1,
    columnspan=2,
    sticky="w"
)

# Website entry
website_entry = Entry(
    website_frame,
    width=24,
    font=ENTRY_FONT
)

# Place website entry
website_entry.pack(side=LEFT)

# Automatically place cursor here
website_entry.focus()

# Search button
search_button = Button(
    website_frame,
    text="Search",
    width=16,
    font=BUTTON_FONT,
    command=search_password
)

# Place search button VERY close to entry
search_button.pack(
    side=LEFT,
    padx=(3, 0)
)


# =========================================================
#                    EMAIL ENTRY
# =========================================================

# Email entry field
email_entry = Entry(
    width=43,
    font=ENTRY_FONT
)

email_entry.grid(
    column=1,
    row=2,
    columnspan=2,
    pady=10,
    sticky="w"
)

# Default email
email_entry.insert(
    0,
    "example@gmail.com"
)


# =========================================================
#                  PASSWORD FRAME
# =========================================================

# Frame keeps password widgets aligned
password_frame = Frame(window)

password_frame.grid(
    column=1,
    row=3,
    columnspan=2,
    sticky="w"
)

# Password entry field
password_entry = Entry(
    password_frame,
    width=24,
    font=ENTRY_FONT
)

# Place password entry
password_entry.pack(side=LEFT)

# Generate password button
generate_password_button = Button(
    password_frame,
    text="Generate Password",
    font=BUTTON_FONT,
    padx=5,
    command=generate_password
)

# Place button beside password field
generate_password_button.pack(
    side=LEFT,
    padx=(5, 0)
)


# =========================================================
#                        ADD BUTTON
# =========================================================

# Add button
add_button = Button(
    text="Add",
    width=38,
    font=BUTTON_FONT,
    command=save_password
)

add_button.grid(
    column=1,
    row=4,
    columnspan=2,
    pady=20,
    sticky="w"
)


# =========================================================
#                    MAIN LOOP
# =========================================================

# Keeps app running
window.mainloop()
