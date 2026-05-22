# =========================================================
#                        IMPORTS
# =========================================================

# Import everything from tkinter
from tkinter import *

# Import popup message boxes
from tkinter import messagebox


# =========================================================
#               PASSWORD GENERATOR FUNCTION
# =========================================================

def generate_password():
    """
    Generates sample password automatically
    """

    # Sample generated password
    password = "A1b2C3d4!"

    # Remove old password
    password_entry.delete(0, END)

    # Insert generated password
    password_entry.insert(0, password)


# =========================================================
#                  SAVE PASSWORD FUNCTION
# =========================================================

def save_password():
    """
    Saves website, email and password into file
    """

    # Get text from entry fields
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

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
        # Save data if user clicks OK
        # -------------------------------------------------

        if is_ok:

            # Open file in append mode
            with open("data.txt", "a") as data_file:

                # Write data into file
                data_file.write(
                    f"{website} | {email} | {password}\n"
                )

            # Clear website field
            website_entry.delete(0, END)

            # Clear password field
            password_entry.delete(0, END)

            # Put cursor back into website field
            website_entry.focus()


# =========================================================
#                    WINDOW SETUP
# =========================================================

# Create main window
window = Tk()

# Set title
window.title("Password Manager")

# Increase window size
window.geometry("750x600")

# Add padding around window
window.config(
    padx=75,
    pady=75
)


# =========================================================
#                    FONT SETTINGS
# =========================================================

# Fonts used in app
LABEL_FONT = ("Arial", 12)
BUTTON_FONT = ("Arial", 11)
ENTRY_FONT = ("Arial", 11)


# =========================================================
#                    CANVAS SETUP
# =========================================================

# Create canvas for logo
canvas = Canvas(
    width=300,
    height=300,
    highlightthickness=0
)

# Load logo image
logo_img = PhotoImage(file="logo.png")

# Add image to canvas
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
#                        ENTRIES
# =========================================================

# Website entry field
website_entry = Entry(
    width=44,
    font=ENTRY_FONT
)

website_entry.grid(
    column=1,
    row=1,
    columnspan=2,
    pady=10,
    sticky="w"
)

# Automatically place cursor here
website_entry.focus()

# Email entry field
email_entry = Entry(
    width=44,
    font=ENTRY_FONT
)

email_entry.grid(
    column=1,
    row=2,
    columnspan=2,
    pady=10,
    sticky="w"
)

# Insert default email
email_entry.insert(0, "example@gmail.com")


# =========================================================
#                  PASSWORD FRAME
# =========================================================

# Frame keeps password entry and button aligned perfectly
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

# ---------------------------------------------------------
# Add LITTLE SPACE between entry and button
# ---------------------------------------------------------

# Generate password button
generate_password_button = Button(
    password_frame,
    text="Generate Password",
    font=BUTTON_FONT,
    padx=5,
    command=generate_password
)

# Small spacing using padx
generate_password_button.pack(
    side=LEFT,
    padx=(5, 0)
)


# =========================================================
#                        ADD BUTTON
# =========================================================

# Make Add button same width as
# password entry + generate password button

add_button = Button(
    text="Add",

    # Bigger width for proper alignment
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

# Keeps application running
window.mainloop()