# Project Navigation Map

## Application Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         START HERE                          │
│                       python main.py                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    LOGIN / REGISTER PAGE                    │
│                        (main.py)                            │
│                                                             │
│  ┌───────────────────────────────────────────────────┐    │
│  │  • Email: [__________]                            │    │
│  │  • Password: [__________]                         │    │
│  │                                                    │    │
│  │  [Login Button]  [Register Button]                │    │
│  └───────────────────────────────────────────────────┘    │
│                                                             │
│  Register Button ──► Opens Registration Form              │
│  Login Button ──► Validates & Opens Create Post Page      │
└─────────────────────────────────────────────────────────────┘
                              │
                     (After Login)
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    CREATE POST PAGE                         │
│                    (create_post.py)                         │
│                                                             │
│  ┌───────────────────────────────────────────────────┐    │
│  │ Post Content: [_____________________]             │    │
│  │ Upload Image: [Select Image]                      │    │
│  │ Field: [Select Field ▼]                           │    │
│  │                                                    │    │
│  │ [Create Post]                                     │    │
│  │                                                    │    │
│  │ Recent Post Display Area                          │    │
│  │ ┌─────────────────────────────────────────┐      │    │
│  │ │ Post content here...                    │      │    │
│  │ │ Likes: 0, Comments: [], Shares: 0       │      │    │
│  │ └─────────────────────────────────────────┘      │    │
│  │                                                    │    │
│  │ [Like] [Comment-Text] [Comment-Audio] [Share]    │    │
│  │ [View All Posts] [Set Notifications] [Logout]    │    │
│  └───────────────────────────────────────────────────┘    │
│                                                             │
│  Navigation Options:                                       │
│  ├─► Comment-Audio Button ──► Opens Audio Feature         │
│  ├─► Set Notifications ──► Opens Notification Window      │
│  ├─► View All Posts ──► Shows All Posts in Popup          │
│  └─► Logout ──► Returns to Login Page                     │
└─────────────────────────────────────────────────────────────┘
       │               │                │
       │               │                │
       ▼               ▼                ▼
┌──────────┐  ┌──────────────┐  ┌─────────────┐
│  AUDIO   │  │ NOTIFICATION │  │  VIEW ALL   │
│ FEATURE  │  │    WINDOW    │  │   POSTS     │
│ (Popup)  │  │  (Separate)  │  │  (Popup)    │
└──────────┘  └──────────────┘  └─────────────┘

```

## Detailed Component Interactions

### 1. Main Application (main.py)
- **Entry Point**: Starts the entire application
- **Manages**: Login, Registration, Main window
- **Stores User**: current_user object
- **Transitions**: Login ➜ Create Post ➜ Logout ➜ Login

### 2. Create Post Page (create_post.py)
- **Receives**: main_app reference for navigation
- **Features**: 
  - Create posts with content, images, fields
  - Like/Comment/Share posts
  - View all posts
  - Access audio comments
  - Set notifications
  - Logout
- **Data Storage**: Saves to posts.json
- **Navigation**: Can go back to login via Logout

### 3. Audio Feature (audio_feature.py)
- **Opens As**: Toplevel window (stays on top)
- **Features**:
  - Record audio comments
  - Play audio comments
  - Manage audio files
- **Storage**: Saves audio files in audio_comments/ folder
- **Independence**: Runs independently but in same process

### 4. Notifications (notifications.py)
- **Opens As**: Separate process (subprocess)
- **Features**:
  - Set notification title
  - Set notification message
  - Set time delay (in minutes)
  - System notification display
- **Independence**: Completely independent process

## File Dependencies

```
main.py
├── imports: tkinter, messagebox, json
└── calls: create_post.StudentApp()

create_post.py
├── imports: tkinter, PIL, datetime, json, subprocess, sys
├── calls: audio_feature.AudioFeature()
└── spawns: notifications.py (as subprocess)

audio_feature.py
├── imports: tkinter, sounddevice, wave, numpy
└── standalone capable

notifications.py
├── imports: tkinter, PIL, plyer
└── completely standalone
```

## Data Flow

```
User Registration:
User Input ──► main.py ──► users.json

User Login:
User Input ──► main.py ──► Read users.json ──► Authenticate

Create Post:
User Input ──► create_post.py ──► posts.json

Post Interactions:
User Action ──► create_post.py ──► Update posts.json

Audio Comments:
User Recording ──► audio_feature.py ──► audio_comments/filename.wav
```

## Session Management

1. **Login**: User credentials validated → current_user set in main_app
2. **Active Session**: User can create/interact with posts
3. **Logout**: current_user cleared → Return to login screen
4. **Data Persistence**: All posts and users saved in JSON files

## Key Integration Points

### From main.py to create_post.py:
```python
def open_create_post(self):
    from create_post import StudentApp
    StudentApp(self.root, self)  # Pass self reference
```

### From create_post.py back to main.py:
```python
def logout(self):
    if self.main_app:
        self.main_app.logout()  # Call main_app's logout
```

### From create_post.py to audio_feature.py:
```python
def open_audio_feature(self):
    audio_window = tk.Toplevel(self.root)
    from audio_feature import AudioFeature
    AudioFeature(audio_window)  # New window
```

### From create_post.py to notifications.py:
```python
def notifi(self):
    subprocess.Popen([sys.executable, "notifications.py"])
```

This architecture ensures clean separation of concerns while maintaining seamless navigation between different features of the application.
