# Quick Start Guide

## Getting Started in 3 Steps

### Step 1: Install Required Packages
```bash
pip install pillow sounddevice wave numpy plyer
```

### Step 2: Run the Application
```bash
cd "f:\fady.py\final project"
python main.py
```

### Step 3: Use the Application

#### First Time Users:
1. Click **"Register"** button
2. Fill in all fields:
   - Name
   - Phone Number
   - Email
   - Gender (Male/Female)
   - Governorate
   - Password
   - Age
   - National ID (must be 14 digits)
3. Click **"Register"** button
4. You'll be taken back to login screen

#### Login:
1. Enter your **Email** and **Password**
2. Click **"Login"** button
3. You'll see the Create Post page

## Main Features

### Creating a Post:
1. Type your post content in "Post Content" field
2. (Optional) Click "Select Image" to add an image
3. Select a Field from dropdown (Networking, Programming, etc.)
4. Click "Create Post"
5. Your post appears in the "Recent Post" area

### Interacting with Posts:
- **Like**: Click the "Like" button
- **Comment (Text)**: Click "text" button, type comment in dialog
- **Comment (Audio)**: Click "Audio" button to open audio recorder
- **Share**: Click "Share" button
- **View All Posts**: Click "View All Posts" to see all posts in scrollable window

### Audio Comments:
1. Click "Audio" button in post area
2. New window opens
3. Type a comment in the input field
4. Click "Add Comment"
5. Select the comment from list
6. Enter duration (seconds) for recording
7. Click "Record Audio for Selected Comment"
8. Choose where to save the audio file
9. Later, select the comment and click "Play Audio" to hear it

### Setting Notifications:
1. Click "Set Notifications" button
2. Enter notification title
3. Enter display message
4. Enter time in minutes (when notification should appear)
5. Click "SET NOTIFICATION!"
6. After the specified time, you'll see a system notification

### Logging Out:
1. Click "Logout" button
2. Returns to login screen
3. Your posts are saved and will be there when you log back in

## Troubleshooting

### "No registered users found" error:
- Make sure users.json file exists in the project folder
- Register at least one user first

### "Posts file is corrupted" warning:
- The app will automatically create a new posts.json file
- Your old posts may be lost

### Image not displaying:
- Make sure the image path is valid
- Use .png, .jpg, .jpeg, or .gif files

### Audio not recording:
- Check if your microphone is working
- Make sure sounddevice package is installed
- Try running as administrator

### Notification not showing:
- Make sure plyer package is installed
- Check system notification settings

## File Structure After Running:
```
f:\fady.py\final project\
├── main.py                  (Start here!)
├── create_post.py
├── audio_feature.py
├── notifications.py
├── users.json              (Created after first registration)
├── posts.json              (Created after first post)
├── audio_comments/         (Created when recording audio)
│   └── *.wav files
├── README.md
├── NAVIGATION_GUIDE.md
└── QUICK_START.md          (This file)
```

## Common Usage Patterns

### Daily Use:
1. Run `python main.py`
2. Login with your credentials
3. Create posts, like, comment, share
4. Logout when done

### Testing Audio Feature:
1. Login to the app
2. Click "Audio" button
3. Add a comment in the audio window
4. Record and play audio

### Managing Notifications:
1. Click "Set Notifications"
2. Set a notification for future time
3. Continue using the app
4. Notification appears after specified time

## Tips

- Keep the main window open while using audio feature
- Notifications run independently - you can close the app after setting them
- All data is saved automatically
- Use "View All Posts" to manage older posts
- You can delete posts from the "View All Posts" window

## Need Help?

Check the detailed [NAVIGATION_GUIDE.md](NAVIGATION_GUIDE.md) for architecture details.

## Happy Posting! 🎉
