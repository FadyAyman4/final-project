# Students' Campus - Social Media Application

## Project Structure

This is a fully integrated social media application for students with the following features:

### Main Files

1. **main.py** - Entry point of the application
   - Login/Register interface
   - User authentication
   - Navigation to other pages

2. **create_post.py** - Post management
   - Create new posts with images and fields
   - Like, comment, and share posts
   - View all posts
   - Access to audio comments
   - Access to notifications
   - Logout functionality

3. **audio_feature.py** - Audio comment system
   - Record audio comments
   - Play audio comments
   - Manage audio files

4. **notifications.py** - Notification system
   - Set timed notifications
   - Display custom alerts

### Data Files

- **users.json** - Stores registered user information
- **posts.json** - Stores all posts and their data

## How Pages are Linked

### Navigation Flow:

```
main.py (Login/Register)
    ↓
create_post.py (Main Feed)
    ├→ audio_feature.py (Audio Comments - Opens in new window)
    ├→ notifications.py (Notifications - Opens as separate process)
    └→ Logout → Returns to main.py (Login)
```

### Key Features:

1. **Single Window Navigation**: The main window transitions smoothly between login and post creation screens
2. **Popup Windows**: Audio feature opens in a new Toplevel window
3. **Separate Process**: Notifications run as an independent process
4. **Logout System**: Returns user to login screen

## Running the Application

### To start the application:
```bash
python main.py
```

### Alternative ways to run individual modules:
- `python create_post.py` - Run post creation directly (for testing)
- `python audio_feature.py` - Run audio feature directly (for testing)
- `python notifications.py` - Run notifications directly

## Fixed Issues

1. ✅ Fixed `_init_` → `__init__` method names
2. ✅ Linked login → post creation
3. ✅ Added logout functionality
4. ✅ Integrated audio feature
5. ✅ Integrated notifications
6. ✅ Single root window management
7. ✅ Proper import statements
8. ✅ Renamed files for proper imports

## Color Scheme

- Background: #D2B48C (Tan)
- Buttons: #7B3F00 (Dark Brown)
- Input Fields: #F5F5DC (Beige)

## Requirements

- tkinter
- PIL (Pillow)
- sounddevice
- wave
- numpy
- plyer
- json
- datetime
