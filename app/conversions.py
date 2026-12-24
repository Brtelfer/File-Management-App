from moviepy import audio
import whisper
import fitz
import pypandoc
import yt_dlp
from pydub import AudioSegment
from pytubefix import YouTube
import subprocess
from moviepy.editor import VideoFileClip
import pillow_heif
from PIL import Image
import webp
from pathlib import Path
import asyncio
from shazamio import Shazam

# ---- Conversions ----
def mp3_to_txt(mp3_file_path: str) -> str:
    model = whisper.load_model("base") 
    output = model.transcribe(
        mp3_file_path, fp16=False, language="en",
        condition_on_previous_text=False, beam_size=5,
        temperature=0.0, no_speech_threshold=0.7,
    )
    return output["text"]

def mp4_to_mp3(mp4_file_path: str, mp3_file_path: str) -> str:
    AudioSegment.from_file(mp4_file_path, format="mp4").export(mp3_file_path, format="mp3")
    return mp3_file_path

def pdf_to_epub(pdf_file_path: str, epub_file_path: str) -> str:
    doc = fitz.open(pdf_file_path)
    html_content = "".join(page.get_text("xhtml") for page in doc)
    doc.close()
    pypandoc.convert_text(
        html_content, "epub", format="html", outputfile=epub_file_path,
        extra_args=["--metadata", "title=Converted Document"],
    )
    return epub_file_path

# To Mp4s:

# Source https://mteke.ghost.io/converting-mov-to-mp4-using-python/

def convert_mov_to_mp4(input_path: str, convert_mov_to_mp4_output_path: str) -> str:
    video_clip = VideoFileClip(input_path)
    
    video_clip.write_videofile(
        convert_mov_to_mp4_output_path,
        codec='libx264',
        audio_codec='aac',
        ffmpeg_params=['-preset', 'fast', '-crf', '23', '-threads', '4']
    )
    return convert_mov_to_mp4_output_path


# Source https://abdullahalrafi.medium.com/mkv-to-mp4-converter-with-python-632a98a0c1fc

def mkv_to_mp4(input_path: str, mkv_to_mp4_output_path: str) -> str:
    subprocess.run(
        ["ffmpeg", "-i", input_path, "-codec", "copy", f"{mkv_to_mp4_output_path}"], check=True)
    return mkv_to_mp4_output_path

# Source: https://gist.github.com/arturschaefer/8bd2162cc2a3a2cb9ede8982416fa4d0

def webm_to_mp4(input_path: str, webm_to_mp4_output_path: str) -> str:

    subprocess.run(["ffmpeg", "-i", input_path, "-c:v", "libx264", "-c:a", "aac", "-y", webm_to_mp4_output_path], check=True)

    return webm_to_mp4_output_path

# To pngs:

# Source - https://stackoverflow.com/a/71328450
# Posted by adel , modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-20, License - CC BY-SA 4.0

def heic_to_png(input_path: str, heic_to_png_output_path: str) -> str:

    heif_file = pillow_heif.read_heif(input_path)
    image = Image.frombytes(
        heif_file.mode,
        heif_file.size,
        heif_file.data,
        "raw",
    )

    image.save(heic_to_png_output_path, format("png"))
    return heic_to_png_output_path

# Source - https://stackoverflow.com/a/73824853
# Posted by Mr Gooseman
# Retrieved 2026-12-20, License - CC BY-SA 4.0

def webp_to_png(input_path: str, webp_to_png_output_path: str) -> str:

    im = webp.load_image(input_path).convert('RGB')
    im.save(webp_to_png_output_path, 'png')

    return webp_to_png_output_path

def avif_to_png(input_path: str, avif_to_png_output_path: str) -> str:

    avifImage = Image.open(input_path)
    avifImage.save(avif_to_png_output_path, 'png')

    return avif_to_png_output_path

# To Mp3s:
# Source https://medium.com/@armaanchaand/converting-216-songs-with-python-ffmpeg-m4a-to-mp3-571b9b421c8e

def m4a_to_mp3(input_path: str, avif_to_png_output_path: str) -> str:

    m4a_file = input_path
    cmd = ["ffmpeg", "-y", "-i", m4a_file, "-vn", "-ab", "192k", avif_to_png_output_path]
    subprocess.run(cmd, check=True, capture_output=True, text=True)

    return avif_to_png_output_path

# Just from the pydub stuff

def flac_to_mp3(input_path: str, avif_to_png_output_path: str) -> str:

    audio = AudioSegment.from_file(input_path, format="flac")
    audio.export(avif_to_png_output_path, format="mp3", bitrate="320k")

    return avif_to_png_output_path

# ---- Media Conversions ----

def youtube_to_mp3(youtube_url: str, output_dir: str) -> str:

    yt = YouTube(youtube_url)
    stream = yt.streams.get_audio_only()

    return stream.download(output_path=output_dir)

def media_to_mp4(youtube_url: str, output_dir: str) -> str:
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': f'{output_dir}/%(title)s.%(ext)s',
        'merge_output_format': 'mp4',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=True)
        return ydl.prepare_filename(info)

# Song detection:
# Source: http://github.com/shazamio/ShazamIO

async def identify_song(path: str) -> str:

    shazam = Shazam()
    out = await shazam.recognize(path)
    track = out.get("track")
    if track:
        print(f"Success!!")
    else:
        print("No match found.")

    return f"{track.get('title')} — {track.get('subtitle')}"