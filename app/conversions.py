import whisper
import fitz
import pypandoc
import yt_dlp
from pydub import AudioSegment
from pytubefix import YouTube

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
