# VidSnapAI - AI-Powered Reel Generator 🎬

VidSnapAI is an automated reel generator that transforms your images and text into engaging video reels with AI-generated voiceovers. Perfect for creating social media content, video presentations, and multimedia stories.

## 🌟 Features

- **Image to Video Conversion**: Upload multiple images to create smooth video transitions
- **AI Text-to-Speech**: Convert your text into natural-sounding voiceovers using ElevenLabs AI
- **Gallery History**: View all your previously created reels in one place
- **Automated Processing**: Background processing queue for generating multiple reels
- **Custom Video Format**: Optimized for social media (1080x1920 portrait format)

## 🛠️ Technologies Used

- **Flask**: Web framework for the application
- **FFmpeg**: Video processing and image-to-video conversion
- **ElevenLabs API**: AI-powered text-to-speech conversion
- **Python**: Backend processing

## 📋 Prerequisites

Before running this project, ensure you have the following installed:

1. **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
2. **FFmpeg**: Required for video processing
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`
3. **ElevenLabs API Key**: Sign up at [ElevenLabs](https://elevenlabs.io/) to get your API key

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd VidSnapAI
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure ElevenLabs API Key

Open `config.py` and replace the placeholder with your own API key:

```python
ELEVENLABS_API_KEY = "your_elevenlabs_api_key_here"
```

**⚠️ IMPORTANT**: Never commit your actual API key to version control. Keep it secure!

### 4. Verify FFmpeg Installation

```bash
ffmpeg -version
```

If FFmpeg is not recognized, ensure it's properly installed and added to your system PATH.

## 🎯 How to Run

### Step 1: Start the Flask Web Application

```bash
python main.py
```

The application will start on `http://localhost:5000`

### Step 2: Start the Background Processor

**IMPORTANT**: Run this in a separate terminal/command prompt window:

```bash
python generate_process.py
```

This script runs in the background and processes the reel generation queue. It checks for new uploads every 10 seconds and automatically generates reels.

**Note**: The background processor must be running continuously for reels to be generated. Keep this terminal window open while using the application.

## 📖 Usage Guide

### Creating a Reel

1. Navigate to `http://localhost:5000` in your web browser
2. Click on "Create" to go to the reel creation page
3. Upload your images (PNG, JPG, or JPEG formats)
4. Enter the text you want to be spoken in the reel
5. Click "Submit" to start the generation process
6. Wait for the background processor to generate your reel (check the terminal running `generate_process.py` for progress)

### Viewing Your Reels

1. Click on "Gallery" in the navigation menu
2. Browse all your previously created reels
3. Play reels directly in the browser

## 📁 Project Structure

```
VidSnapAI/
├── main.py                     # Flask web application (frontend routes)
├── generate_process.py         # Background processor for reel generation
├── text_to_audio.py           # ElevenLabs API integration for TTS
├── config.py                  # Configuration file (API keys)
├── requirements.txt           # Python dependencies
├── done.txt                   # Tracks completed reel generations
├── sample_input_ffmpeg.txt    # Example format for FFmpeg input
├── user_uploads/              # User uploaded images and prompts (by UUID)
│   └── [uuid]/                # Each upload session has its own folder
│       ├── image1.jpg
│       ├── image2.jpg
│       ├── prompt.txt         # User's text input
│       ├── input.txt          # FFmpeg input file list
│       └── audio.mp3          # Generated audio file
├── static/
│   ├── reels/                 # Generated video reels (output)
│   ├── css/                   # Stylesheets
│   └── songs/                 # Additional audio resources
└── templates/                 # HTML templates
    ├── base.html
    ├── index.html
    ├── create.html
    └── gallery.html
```

## 🎨 Image Input Format

When uploading images, they should be:
- Formats: PNG, JPG, or JPEG
- Recommended: At least 1080x1920 (portrait) or high resolution
- Each image will display for 2 seconds in the final reel.

### Custom Image Duration

If you want to modify how long each image displays, edit the `input.txt` file format in `main.py` (line 40):

```python
f.write(f"file '{fl}'\nduration 2\n")  # Change '2' to your desired duration in seconds
```

For manual FFmpeg operations, refer to `sample_input_ffmpeg.txt` for the proper format.

## 🔄 How It Works

1. **Upload Phase**: User uploads images and text via the web interface
   - Files are saved to `user_uploads/[uuid]/`
   - Text is saved as `prompt.txt`
   - Image list is formatted as `input.txt` for FFmpeg

2. **Processing Phase**: Background processor (`generate_process.py`) monitors for new folders
   - Converts text to speech using ElevenLabs API → `audio.mp3`
   - Runs FFmpeg to combine images and audio → final reel video
   - Saves completed reel to `static/reels/[uuid].mp4`
   - Logs completion in `done.txt` to avoid reprocessing

3. **Gallery Phase**: Users can view all generated reels in the gallery

## ⚙️ Configuration Options

### Change Voice Settings

Edit `text_to_audio.py` to customize the AI voice:

```python
voice_id="pNInz6obpgDQGcFmaJgB"  # Change to different ElevenLabs voice ID
```

Available voice IDs can be found in your ElevenLabs dashboard.

### Adjust Video Settings

Edit the FFmpeg command in `generate_process.py` (line 15) to customize:
- Resolution: Change `1080:1920` to your desired dimensions
- Frame rate: Change `-r 30` to your preferred FPS
- Video codec: Change `libx264` to other codecs

## 🔒 Security & Best Practices

### .gitignore Configuration

**IMPORTANT**: Exclude sensitive files from version control:

```gitignore
# API Keys
config.py

# User Data
user_uploads/
static/reels/
done.txt

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Virtual Environment
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo
```

Create a `config.example.py` for others:

```python
ELEVENLABS_API_KEY = "your_api_key_here"
```

## 🐛 Troubleshooting

### Reels Not Generating

- Ensure `generate_process.py` is running in a separate terminal
- Check terminal output for error messages
- Verify FFmpeg is installed: `ffmpeg -version`
- Ensure ElevenLabs API key is valid

### FFmpeg Errors

- Make sure FFmpeg is in your system PATH
- On Windows, you may need to restart your terminal after installation
- Test with: `ffmpeg -version`

### Audio Not Generated

- Verify your ElevenLabs API key in `config.py`
- Check your ElevenLabs account quota/credits
- Review `generate_process.py` terminal for API errors

### Images Not Uploading

- Verify allowed file extensions (png, jpg, jpeg)
- Check that `user_uploads/` folder exists and has write permissions

## 📝 Notes

- The `generate_process.py` script is NOT parallelized - it processes one reel at a time
- Each upload session gets a unique UUID to avoid conflicts
- Reels are automatically saved with the UUID as the filename
- `done.txt` prevents duplicate processing of the same folder
- Default video output: 1080x1920 @ 30fps, H.264 codec, AAC audio

## 🤝 Contributing

Feel free to fork this project and customize it for your needs!

## 📄 License

This project is open source and available for personal and educational use.

---

**Enjoy creating amazing reels with VidSnapAI! 🎥✨**
