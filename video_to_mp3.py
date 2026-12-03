#converts all videos to mp3
import os
import subprocess

files=os.listdir("videos")
print(files)
for file in files:
    print(file)
    tutorial_number=file.replace("video","").replace(".mp4","")
    print(tutorial_number)
    file_name="video"
    print(tutorial_number,file_name)
    subprocess.run(["ffmpeg","-i",f"videos/{file}",f"audios/{tutorial_number}_{file_name}.mp3"])