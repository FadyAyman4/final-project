import tkinter as tk
from tkinter import messagebox, scrolledtext
import json
from datetime import datetime

class StudentApp:
    def __init__(self, root, main_app):
        self.root = root
        self.main_app = main_app
        self.root.title("Students' Campus - Home")
        self.root.configure(bg='#D2B48C')
        
        self.create_main_interface()
    
    def create_main_interface(self):
        # Top frame for user info and logout
        top_frame = tk.Frame(self.root, bg='#D2B48C')
        top_frame.pack(fill='x', padx=10, pady=5)
        
        user_label = tk.Label(top_frame, text=f"Welcome, {self.main_app.current_user['name']}", 
                             bg='#D2B48C', font=('Arial', 12, 'bold'))
        user_label.pack(side='left')
        
        logout_button = tk.Button(top_frame, text="Logout", command=self.main_app.logout,
                                 bg="#7B3F00", fg="white")
        logout_button.pack(side='right')
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#D2B48C')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left side - Create Post
        left_frame = tk.LabelFrame(main_frame, text="Create New Post", bg='#D2B48C',
                                   font=('Arial', 14, 'bold'), padx=10, pady=10)
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(left_frame, text="Post Content:", bg='#D2B48C').pack(anchor='w', pady=5)
        
        self.post_text = scrolledtext.ScrolledText(left_frame, height=10, width=50,
                                                   wrap=tk.WORD)
        self.post_text.pack(fill='both', expand=True, pady=5)
        
        post_button = tk.Button(left_frame, text="Post", command=self.create_post,
                               bg="#7B3F00", fg="white", font=('Arial', 12))
        post_button.pack(pady=10)
        
        # Right side - View Posts
        right_frame = tk.LabelFrame(main_frame, text="Campus Feed", bg='#D2B48C',
                                    font=('Arial', 14, 'bold'), padx=10, pady=10)
        right_frame.pack(side='right', fill='both', expand=True)
        
        refresh_button = tk.Button(right_frame, text="Refresh Feed", 
                                   command=self.load_posts,
                                   bg="#7B3F00", fg="white")
        refresh_button.pack(pady=5)
        
        self.posts_display = scrolledtext.ScrolledText(right_frame, height=30, width=60,
                                                       wrap=tk.WORD, state='disabled')
        self.posts_display.pack(fill='both', expand=True, pady=5)
        
        # Load existing posts
        self.load_posts()
    
    def create_post(self):
        content = self.post_text.get("1.0", tk.END).strip()
        
        if not content:
            messagebox.showwarning("Warning", "Post content cannot be empty!")
            return
        
        post = {
            'author': self.main_app.current_user['name'],
            'email': self.main_app.current_user['email'],
            'content': content,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        if self.save_post(post):
            messagebox.showinfo("Success", "Post created successfully!")
            self.post_text.delete("1.0", tk.END)
            self.load_posts()
        else:
            messagebox.showerror("Error", "Failed to create post.")
    
    def save_post(self, post):
        try:
            try:
                with open("posts.json", "r") as file:
                    posts = json.load(file)
            except FileNotFoundError:
                posts = []
            
            posts.insert(0, post)  # Add new post at the beginning
            
            with open("posts.json", "w") as file:
                json.dump(posts, file, indent=4)
            
            return True
        except Exception as e:
            print(f"Error saving post: {e}")
            return False
    
    def load_posts(self):
        try:
            with open("posts.json", "r") as file:
                posts = json.load(file)
        except FileNotFoundError:
            posts = []
        
        self.posts_display.config(state='normal')
        self.posts_display.delete("1.0", tk.END)
        
        if not posts:
            self.posts_display.insert(tk.END, "No posts yet. Be the first to post!\n")
        else:
            for post in posts:
                self.posts_display.insert(tk.END, f"{'='*60}\n")
                self.posts_display.insert(tk.END, f"Author: {post['author']}\n")
                self.posts_display.insert(tk.END, f"Time: {post['timestamp']}\n")
                self.posts_display.insert(tk.END, f"\n{post['content']}\n")
                self.posts_display.insert(tk.END, f"{'='*60}\n\n")
        
        self.posts_display.config(state='disabled')