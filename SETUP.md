# Setup Instructions

## Install All Required Packages

### Option 1: Using requirements.txt (Recommended)
```bash
pip install -r requirements.txt
```

### Option 2: Manual Installation
```bash
pip install Pillow sounddevice numpy plyer
```

## Package Details

- **Pillow**: Image processing (for displaying images in posts)
- **sounddevice**: Audio recording and playback
- **numpy**: Numerical operations (required by sounddevice)
- **plyer**: Cross-platform notifications
- **wave**: Audio file handling (built-in to Python)

## Verify Installation

After installing, run this to verify:
```bash
python -c "import PIL, sounddevice, numpy, plyer; print('All packages installed successfully!')"
```

## Run the Application

```bash
python main.py
```

## Troubleshooting

### If Pillow fails to install:
```bash
pip install --upgrade pip
pip install Pillow
```

### If sounddevice fails:
```bash
# Windows
pip install sounddevice --upgrade

# If still fails, install PortAudio first
```

### If plyer notifications don't work:
- Windows: Should work out of the box
- Linux: May need to install notification daemon
- Mac: Should work with system notifications

## Quick Test

1. Install packages
2. Run `python main.py`
3. Register a user
4. Login
5. Create a post
6. Test all features!
