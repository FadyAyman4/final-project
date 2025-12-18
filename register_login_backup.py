
import tkinter as tk
from tkinter import messagebox
import json

class App:
    def _init_(self, root):
        self.root = root
        self.root.title("Students' Campus")
        self.root.configure(bg='#D2B48C')
        self.root.geometry("300x200")

        self.create_login_interface()

    def create_login_interface(self):
        tk.Label(self.root, text="Email:", bg='#D2B48C').grid(row=0, column=0)
        self.email_entry = tk.Entry(self.root)
        self.email_entry.grid(row=0, column=1)

        tk.Label(self.root, text="Password:", bg='#D2B48C').grid(row=1, column=0)
        self.password_entry = tk.Entry(self.root, show='*')
        self.password_entry.grid(row=1, column=1)

        login_button = tk.Button(self.root, text="Login", command=self.login, bg="#7B3F00")
        login_button.grid(row=2, column=0)

        register_button = tk.Button(self.root, text="Register", command=self.open_register, bg='#7B3F00')
        register_button.grid(row=2, column=1)

    def login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        if not email or not password:
            messagebox.showerror("Error", "Please fill in both email and password fields.")
            return

        try:
            with open("users.json", "r") as file:
                users = json.load(file)
                for user in users:
                    if user['email'] == email and user['password'] == password:
                        messagebox.showinfo("Login", f"Welcome ya, {user['name']}")
                        import createPost
                        return
        except FileNotFoundError:
            messagebox.showerror("Error", "No registered users found. Please register.")

        messagebox.showerror("Error", "User not found. Please register.")

    def open_register(self):
        self.root.destroy()
        register_root = tk.Tk()
        RegisterWindow(register_root)


class RegisterWindow:
    def _init_(self, register_root):
        self.register_root = register_root
        self.register_root.title("Register")
        self.register_root.configure(bg='#D2B48C')

        self.gender_var = tk.StringVar()
        self.create_register_interface()

    def create_register_interface(self):
        fields = [
            ("Name:", tk.Entry),
            ("Phone Number:", tk.Entry),
            ("Email:", tk.Entry),
            ("Gender:", None),
            ("Governorate:", tk.Entry),
            ("Password:", tk.Entry),
            ("Age:", tk.Entry),
            ("National ID:", tk.Entry),
        ]

        self.entries = {}

        for i, (label, entry_type) in enumerate(fields):
            tk.Label(self.register_root, text=label, bg='#D2B48C').grid(row=i, column=0)

            if entry_type:
                entry = entry_type(self.register_root)
                entry.grid(row=i, column=1)
                self.entries[label] = entry
            else:
                tk.Radiobutton(self.register_root, text="Male", variable=self.gender_var, value="Male", bg='#D2B48C').grid(row=i, column=1, sticky='w')
                tk.Radiobutton(self.register_root, text="Female", variable=self.gender_var, value="Female", bg='#D2B48C').grid(row=i, column=1, sticky='e')

        register_button = tk.Button(self.register_root, text="Register", command=self.register, bg="#7B3F00")
        register_button.grid(row=len(fields), column=0, columnspan=2)

        back_button = tk.Button(self.register_root, text="Back", command=self.go_back, bg="#7B3F00")
        back_button.grid(row=len(fields) + 1, column=0, columnspan=2, pady=10)

    def register(self):
        national_id = self.entries["National ID:"].get()
        if not national_id.isdigit() or len(national_id) != 14:
            messagebox.showerror("Error", "National ID must be 14 digits.")
            return

        user_info = {
            'name': self.entries["Name:"].get(),
            'phone': self.entries["Phone Number:"].get(),
            'email': self.entries["Email:"].get(),
            'gender': self.gender_var.get(),
            'governorate': self.entries["Governorate:"].get(),
            'password': self.entries["Password:"].get(),
            'age': self.entries["Age:"].get(),
            'national_id': national_id
        }

        if self.save_to_json(user_info):
            messagebox.showinfo("Success", "Registration successful!")
            for entry in self.entries.values():
                entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "User with this email already exists.")

    def save_to_json(self, user_info):
        try:
            with open("users.json", "r") as file:
                users = json.load(file)
        except FileNotFoundError:
            users = []

        for user in users:
            if user['email'] == user_info['email']:
                return False

        users.append(user_info)

        with open("users.json", "w") as file:
            json.dump(users, file)

        return True

    def go_back(self):
        self.register_root.destroy()
        root = tk.Tk()
        App(root)



root = tk.Tk()
app = App(root)
root.mainloop()