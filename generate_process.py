# This file looks for new folders inside user_uploads and generates reels for each of them. It can be run as a separate process or as a thread within the main Flask app.
import os
from text_to_audio import text_to_speech_file
import time
import subprocess

def text_to_audio(folder):
   print(folder)
   with open(f"user_uploads/{folder}/prompt.txt", "r") as f:
        prompt_text = f.read()
   text_to_speech_file(prompt_text, folder)

def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 -i user_uploads/{folder}/input.txt -i user_uploads/{folder}/audio.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" -c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p static/reels/{folder}.mp4'''
    subprocess.run(command, shell=True, check=True)
    print(folder)

if __name__ == "__main__":
    while True:
        print("Processing queue...")
        with open("done.txt", "r") as f:
            done_folders = f.read().splitlines()

        folders = os.listdir("user_uploads")
        for folder in folders:
            if folder not in done_folders:
                text_to_audio(folder) # generate the audio.mp3 from prmpt.txt
                create_reel(folder) # convert the images and audio inside the folder to a reel
                with open("done.txt", "a") as f:
                    f.write(folder + "\n")

        time.sleep(10) # check for new folders every 10 seconds