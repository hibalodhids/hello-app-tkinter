import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

# Function to handle file upload
def upload_file():
    file_path = filedialog.askopenfilename(title="Select a file")
    if file_path:
        file_label.config(text=f"File selected: {file_path}")
        file_entry.delete(0, tk.END)
        file_entry.insert(0, file_path)

# Function to handle form submission
def submit_form():
    name = name_entry.get()
    dob = dob_entry.get()
    gender = gender_var.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_entry.get("1.0", tk.END).strip()  # Multi-line input
    uploaded_file = file_entry.get()

    # Check if all fields are filled
    if name and dob and gender and email and phone and address and uploaded_file:
        # Process the data here (save to file, database, etc.)
        messagebox.showinfo("Form Submitted", f"Name: {name}\nDOB: {dob}\nGender: {gender}\nEmail: {email}\nPhone: {phone}\nAddress: {address}\nFile: {uploaded_file}")
    else:
        messagebox.showwarning("Form Incomplete", "Please fill all fields and upload a file.")

# Set up the main Tkinter window
root = tk.Tk()
root.title("Admission Form")
root.geometry("500x600")

# Name field
name_label = tk.Label(root, text="Full Name:")
name_label.pack(pady=5)
name_entry = tk.Entry(root)
name_entry.pack(pady=5)

# Date of Birth field
dob_label = tk.Label(root, text="Date of Birth (YYYY-MM-DD):")
dob_label.pack(pady=5)
dob_entry = tk.Entry(root)
dob_entry.pack(pady=5)

# Gender field (radio buttons)
gender_label = tk.Label(root, text="Gender:")
gender_label.pack(pady=5)
gender_var = tk.StringVar(value="Male")  # Default value is Male
gender_male = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male")
gender_male.pack()
gender_female = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female")
gender_female.pack()
gender_other = tk.Radiobutton(root, text="Other", variable=gender_var, value="Other")
gender_other.pack()

# Email field
email_label = tk.Label(root, text="Email:")
email_label.pack(pady=5)
email_entry = tk.Entry(root)
email_entry.pack(pady=5)

# Phone Number field
phone_label = tk.Label(root, text="Phone Number:")
phone_label.pack(pady=5)
phone_entry = tk.Entry(root)
phone_entry.pack(pady=5)

# Address field (multi-line)
address_label = tk.Label(root, text="Address:")
address_label.pack(pady=5)
address_entry = tk.Text(root, height=4, width=40)  # Multi-line text widget
address_entry.pack(pady=5)

# File upload section
file_label = tk.Label(root, text="No file selected")
file_label.pack(pady=5)
file_button = tk.Button(root, text="Upload File", command=upload_file)
file_button.pack(pady=5)

file_entry = tk.Entry(root)
file_entry.pack(pady=5)

# Submit button
submit_button = tk.Button(root, text="Submit", command=submit_form)
submit_button.pack(pady=20)

# Start the main event loop
root.mainloop()
