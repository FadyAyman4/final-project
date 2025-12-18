import tkinter as tk
from tkinter import messagebox
import json

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Students' Campus")
        self.root.configure(bg='#D2B48C')
        self.root.geometry("300x200")
        self.current_user = None
        
        self.create_login_interface()

    def create_login_interface(self):
        # Clear all widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("300x200")
        
        tk.Label(self.root, text="Email:", bg='#D2B48C').grid(row=0, column=0, padx=10, pady=10)
        self.email_entry = tk.Entry(self.root)
        self.email_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.root, text="Password:", bg='#D2B48C').grid(row=1, column=0, padx=10, pady=10)
        self.password_entry = tk.Entry(self.root, show='*')
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        login_button = tk.Button(self.root, text="Login", command=self.login, bg="#7B3F00", fg="white")
        login_button.grid(row=2, column=0, padx=10, pady=10)

        register_button = tk.Button(self.root, text="Register", command=self.open_register, bg='#7B3F00', fg="white")
        register_button.grid(row=2, column=1, padx=10, pady=10)

    def login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        if not email or not password:
            self.root.update()
            messagebox.showerror("Error", "Please fill in both email and password fields.", parent=self.root)
            return

        try:
            with open("users.json", "r") as file:
                users = json.load(file)
                for user in users:
                    if user['email'] == email and user['password'] == password:
                        self.current_user = user
                        self.root.update()
                        messagebox.showinfo("Login Success", f"Welcome, {user['name']}!", parent=self.root)
                        self.open_create_post()
                        return
        except FileNotFoundError:
            self.root.update()
            messagebox.showerror("Error", "No registered users found. Please register.", parent=self.root)
            return

        self.root.update()
        messagebox.showerror("Login Failed", "Invalid email or password. Please try again.", parent=self.root)

    def open_register(self):
        self.create_register_interface()

    def create_register_interface(self):
        # Clear all widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("400x400")
        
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
        self.gender_var = tk.StringVar()

        for i, (label, entry_type) in enumerate(fields):
            tk.Label(self.root, text=label, bg='#D2B48C').grid(row=i, column=0, padx=10, pady=5)

            if entry_type:
                entry = entry_type(self.root)
                entry.grid(row=i, column=1, padx=10, pady=5)
                self.entries[label] = entry
            else:
                tk.Radiobutton(self.root, text="Male", variable=self.gender_var, value="Male", bg='#D2B48C').grid(row=i, column=1, sticky='w')
                tk.Radiobutton(self.root, text="Female", variable=self.gender_var, value="Female", bg='#D2B48C').grid(row=i, column=1, sticky='e')

        register_button = tk.Button(self.root, text="Register", command=self.register, bg="#7B3F00", fg="white")
        register_button.grid(row=len(fields), column=0, columnspan=2, pady=10)

        back_button = tk.Button(self.root, text="Back", command=self.create_login_interface, bg="#7B3F00", fg="white")
        back_button.grid(row=len(fields) + 1, column=0, columnspan=2, pady=10)

    def register(self):
        national_id = self.entries["National ID:"].get()
        if not national_id.isdigit() or len(national_id) != 14:
            self.root.update()
            messagebox.showerror("Validation Error", "National ID must be exactly 14 digits.", parent=self.root)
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
        
        # Validate all fields are filled
        if not all([user_info['name'], user_info['phone'], user_info['email'], 
                   user_info['gender'], user_info['governorate'], user_info['password'], user_info['age']]):
            self.root.update()
            messagebox.showerror("Validation Error", "Please fill in all fields.", parent=self.root)
            return

        if self.save_to_json(user_info):
            self.root.update()
            messagebox.showinfo("Registration Success", "Registration completed successfully!\nYou can now login.", parent=self.root)
            self.create_login_interface()
        else:
            self.root.update()
            messagebox.showerror("Registration Failed", "A user with this email already exists.", parent=self.root)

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
            json.dump(users, file, indent=4)

        return True

    def open_create_post(self):
        from create_post import StudentApp
        # Clear all widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.root.geometry("1600x900")
        StudentApp(self.root, self)

    def logout(self):
        self.current_user = None
        self.create_login_interface()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
