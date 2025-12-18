
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import simpledialog
from PIL import ImageTk, Image
import datetime
import json
import subprocess
import sys

class Post:
    def __init__(self, content, image=None, emotion=None):   # Post Class: Manages content, likes, comments, and shares.
        self.content = content
        self.image = image
        self.emotion = emotion
        self.likes = 0
        self.comments = []
        self.shares = 0
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def like_post(self):
        self.likes += 1

    def comment_post(self, comment):
        self.comments.append(f"{comment}")

    def share_post(self):
        self.shares += 1

    def display_post(self):
        return (f"Post: {self.content}\n"
                #f"Image: {self.image}\n"
                f"Filed: {self.emotion}\n"
                f"Likes: {self.likes}, Comments: {self.comments}, Shares: {self.shares}\n"
                f"{self.timestamp}")

    def to_dict(self):
        return {
            "content": self.content,
            "image": self.image,
            "emotion": self.emotion,
            "likes": self.likes,
            "comments": self.comments,
            "shares": self.shares,
            "timestamp": self.timestamp
        }


# GUI Application for Social Media
class StudentApp:
    def __init__(self, root, main_app=None):
        self.root = root
        self.main_app = main_app
        self.root.title("Create Post")
        self.root.configure(bg="#D2B48C")
        self.root.geometry("1600x900")
        self.posts = []
        self.load_posts()

        #self.current_user = None  # initially
        # Create GUI elements
        self.label_post_content = tk.Label(root, text="Post Content:", padx=20, pady=30, font=("Courier New", 14), bg="#D2B48C")
        self.entry_post_content = tk.Entry(root,width=30, font=("Courier New", 10),bg="#F5F5DC")

        self.label_image = tk.Label(root, text="Upload Image:", padx=20, pady=5, font=("Courier New", 14), bg="#D2B48C")
        self.button_upload_image = tk.Button(root, text="Select Image", command=self.upload_image, font=("Courier New", 10),bg="#7B3F00")

        self.label_emotion = tk.Label(root, text="Field:", padx=20, pady=5, font=("Courier New", 14),bg="#D2B48C")
        self.combo_emotion = ttk.Combobox(root, values= ["Networking", "Programming", "Database", "Web Development", "AI", "Cybersecurity", "Communication"], font=("Courier New", 10))
        self.combo_emotion.set("Select Field")

        self.button_create_post = tk.Button(root, text="Create Post", font=("Courier New", 10), command=self.create_post, bg="#7B3F00")

        self.label_recent_post = tk.Label(root, text="Recent Post:", font=("Courier New", 14), bg="#D2B48C")
        self.text_recent_post = tk.Text(root, height=7, width=50,font=("Courier New", 10),bg="#F5F5DC")

        self.label_image_display = tk.Label(root)  # Label to display the image

        self.button_like = tk.Button(root, text="Like", command=self.like_post, font=("Courier New", 10),bg="#7B3F00")
        self.button_commentT = tk.Button(root, text="text", command=self.comment_post, font=("Courier New", 10),bg="#7B3F00")
        self.button_commentA = tk.Button(root, text="Audio", command=lambda: self.open_audio_feature(),font=("Courier New", 10), bg="#7B3F00", )
        self.button_share = tk.Button(root, text="Share", command=self.share_post, font=("Courier New", 10),bg="#7B3F00")
        self.button_view_all_posts = tk.Button(root, text="View All Posts", command=self.view_all_posts, font=("Courier New", 10),bg="#7B3F00")
        self.button_notifi = tk.Button(root, text="Set Notifications", command=self.notifi,font=("Courier New", 10), bg="#7B3F00")
        self.button_logout = tk.Button(root, text="Logout", command=self.logout, font=("Courier New", 10), bg="#7B3F00")

        self.label_post_content.grid(row=1, column=0)
        self.entry_post_content.grid(row=1, column=1)

        self.label_image.grid(row=2, column=0)
        self.button_upload_image.grid(row=2, column=1)

        self.label_emotion.grid(row=3, column=0)
        self.combo_emotion.grid(row=3, column=1)

        self.button_create_post.grid(row=4, column=1)

        self.label_recent_post.grid(row=5, column=0, pady=10)
        self.text_recent_post.grid(row=6, column=0, columnspan=3)

        self.image_path = None

        self.label_image_display.grid(row=7, column=0, columnspan=3)  # Place it below the text area

        self.button_like.grid(row=8, column=0, padx=10, pady=10)
        self.button_commentT.grid(row=8, column=1, padx=10, pady=10)
        self.button_commentA.grid(row=8, column=2, padx=10, pady=10)
        self.button_share.grid(row=8, column=3, padx=10, pady=10)

        self.button_view_all_posts.grid(row=9, column=1, pady=10)
        self.button_notifi.grid(row=9, column=2,pady=10)
        self.button_logout.grid(row=9, column=3, pady=10)


    def open_audio_feature(self):
        # Launch audio feature in a new window
        audio_window = tk.Toplevel(self.root)
        from audio_feature import AudioFeature
        AudioFeature(audio_window)

    def notifi(self):
        # Launch notifications in a separate process
        subprocess.Popen([sys.executable, "notifications.py"], cwd=r"f:\fady.py\final project")

    def upload_image(self):
        self.image_path = filedialog.askopenfilename(title="Select an image", filetypes=[("Image Files", ".png;.jpg;.jpeg;.gif")])
        if self.image_path:
            messagebox.showinfo("Image Selected", f"Image uploaded: {self.image_path}")

    def create_post(self):
        content = self.entry_post_content.get()
        emotion = self.combo_emotion.get()
        if content:
            post = Post(content, image=self.image_path, emotion=emotion)
            self.posts.append(post)
            self.update_recent_post_display()
            self.save_posts()
            messagebox.showinfo("Post Created", "Your post has been created successfully.")
            self.entry_post_content.delete(0, tk.END)
            self.combo_emotion.set("Select Emotion")
            self.image_path = None
        else:
            messagebox.showwarning("Error", "Post content cannot be empty.")

    def like_post(self):
        if not self.posts:
            messagebox.showwarning("Error", "No posts available to like.")
            return
        else:
            self.posts[-1].like_post()
            self.update_recent_post_display()
            self.save_posts()

    def comment_post(self):
        if not self.posts:
            messagebox.showwarning("Error", "No posts available to comment on.")
            return  # Exit the method if no posts available
        else:
            comment = simpledialog.askstring("Comment", "Enter your comment:")
            if comment:
                self.posts[-1].comment_post(comment)
                self.update_recent_post_display()
                self.save_posts()

    def share_post(self):
        if not self.posts:
            messagebox.showwarning("Error", "No posts available to share.")
            return  # Exit the method if no posts available
        else:
            self.posts[-1].share_post()
            self.update_recent_post_display()
            self.save_posts()

    def update_recent_post_display(self):
        self.text_recent_post.delete(1.0, tk.END)
        self.label_image_display.config(image='')
        if self.posts:
            recent_post = self.posts[-1]
            self.text_recent_post.insert(tk.END, recent_post.display_post())
            if recent_post.image:
                self.show_image(recent_post.image)
        else:
            self.text_recent_post.insert(tk.END, "No posts available.")

    def show_image(self, image_path):
        img = Image.open(image_path)
        img = img.resize((400, 200))
        self.img_tk = ImageTk.PhotoImage(img)
        self.label_image_display.config(image=self.img_tk)  # Display

    def view_all_posts(self):
        all_posts_window = tk.Toplevel(self.root) # Create a new window
        all_posts_window.title("All Posts")
        all_posts_window.geometry("500x600")
        #all_posts_window.configure(bg="#D2B48C")

        # Create a Frame to hold the posts and a Scrollbar
        posts_frame = tk.Frame(all_posts_window)
        posts_frame.pack(fill=tk.BOTH, expand=True)

        # Create a Canvas to hold the posts
        canvas = tk.Canvas(posts_frame)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Create a Scrollbar and attach it to the Canvas
        scrollbar = tk.Scrollbar(posts_frame, command=canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        canvas.configure(yscrollcommand=scrollbar.set)  #it can scroll up and down

        # Create a Frame to hold all the posts, which will be displayed on the Canvas
        self.posts_container = tk.Frame(canvas)
        self.posts_container.configure(bg="#D2B48C")

        # Create a window in the Canvas to contain the posts frame
        canvas.create_window((0, 0), window=self.posts_container, anchor='nw')

        # Function to update the scroll region
        def on_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"),bg="#D2B48C")

        self.posts_container.bind("<Configure>", on_configure)

        if self.posts:
            for post in self.posts:
                post_frame = tk.Frame(self.posts_container)
                post_frame.pack(pady=10, padx=20)
                #post_frame.configure(bg="#D2B48C")

                # Center the content of the post frame
                label_content = tk.Label(post_frame, text=post.display_post(), justify=tk.CENTER, font=("Courier New", 10),bg="#D2B48C")
                label_content.pack(pady=5)

                if post.image:
                    self.show_image_in_post(post.image, post_frame)

                # Center buttons
                button_frame = tk.Frame(post_frame)
                button_frame.pack(pady=5)

                button_like = tk.Button(button_frame, text="Like", command=lambda p=post: self.like_specific_post(p), font=("Courier New", 10), bg="#7B3F00")
                button_like.pack(side=tk.LEFT, padx=5)

                button_comment = tk.Button(button_frame, text="Comment", command=lambda p=post: self.comment_on_specific_post(p),font=("Courier New", 10), bg="#7B3F00")
                button_comment.pack(side=tk.LEFT, padx=5)

                button_share = tk.Button(button_frame, text="Share", command=lambda p=post: self.share_specific_post(p),font=("Courier New", 10), bg="#7B3F00")
                button_share.pack(side=tk.LEFT, padx=5)

                # Add Delete button
                button_delete = tk.Button(button_frame, text="Delete", command=lambda p=post: self.delete_post(p),font=("Courier New", 10),bg="#7B3F00")
                button_delete.pack(side=tk.LEFT, padx=5)
        else:
            no_posts_label = tk.Label(self.posts_container, text="No posts available.")
            no_posts_label.pack(pady=20)

    def show_image_in_post(self, image_path, post_frame):
        img = Image.open(image_path)
        img = img.resize((400, 200))
        img_tk = ImageTk.PhotoImage(img)
        label_image = tk.Label(post_frame, image=img_tk)
        label_image.image = img_tk  # to not delete image
        label_image.pack()

    def like_specific_post(self, post):
        post.like_post()
        self.save_posts()

    def comment_on_specific_post(self, post):
        comment = simpledialog.askstring("Comment", "Enter your comment:")
        if comment:
            post.comment_post(comment)
            self.save_posts()

    def share_specific_post(self, post):
        post.share_post()
        self.save_posts()

    def save_posts(self):
        file = open("posts.json", 'w')
        posts_data = []
        for post in self.posts:
            posts_data.append(post.to_dict())
        json.dump(posts_data, file, indent=4)
        file.close()

    def load_posts(self):
        file = open("posts.json", "r")
        posts_data = json.load(file)
        file.close()
        for post_data in posts_data:
            post = Post(content=post_data["content"], image=post_data["image"], emotion=post_data["emotion"])
            post.likes = post_data["likes"]
            post.comments = post_data["comments"]
            post.shares = post_data["shares"]
            post.timestamp = post_data["timestamp"]
            self.posts.append(post)

    def delete_post(self, post_to_delete):
        self.posts.remove(post_to_delete)
        self.save_posts()
        self.view_all_posts()

    def logout(self):
        if self.main_app:
            self.main_app.logout()
        else:
            messagebox.showinfo("Logout", "Logged out successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()