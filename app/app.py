import os
from datetime import datetime
from os import path
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash, g
from werkzeug.utils import secure_filename
import asyncio

from app.db_access import (
    UPLOAD_DIR,
    OUTPUT_DIR,
    get_db,
    Row_Extraction_and_Update,
    Store_Submit_Data,
    remove_local_file,
)
from app.conversions import (
    mp3_to_txt,
    mp4_to_mp3,
    pdf_to_epub,
    media_to_mp4,
    convert_mov_to_mp4,
    mkv_to_mp4,
    webm_to_mp4,
    heic_to_png,
    webp_to_png,
    avif_to_png,
    m4a_to_mp3,
    flac_to_mp3,
    identify_song
)
import app.sql_queries as Q

app = Flask(__name__)

@app.route("/delete/<int:media_id>", methods=["DELETE"])
def delete_row(media_id):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(Q.SELECT_FILE_NAME_BY_MEDIA_ID, (media_id,))
    file_name = cursor.fetchone()[0]

    remove_local_file(file_name)

    cursor.execute(Q.DELETE_CONVERSION_BY_TYPE_ID, (media_id,))
    cursor.execute(Q.DELETE_MEDIA_BY_TYPE_ID,      (media_id,))
    cursor.execute(Q.DELETE_MEDIA_TYPE_BY_TYPE_ID, (media_id,))
    
    db.commit()
    cursor.close()
    db.close()
    return jsonify(message="Row deleted successfully")

# ---- Updating media notes ----
@app.route("/update_notes/<int:media_id>", methods=["PUT"])
def update_notes(media_id):
    data = request.get_json()
    notes = data.get("notes")

    db = get_db()
    cursor = db.cursor()

    cursor.execute(Q.UPDATE_MEDIA_NOTES, (notes, media_id))

    db.commit()
    cursor.close()
    db.close()
    return jsonify(message="Notes updated successfully", notes=notes, media_id=media_id)

# ---- Updating media link ----
@app.route("/update_link/<int:media_id>", methods=["PUT"])
def update_link(media_id):
    data = request.get_json()
    link = data.get("link")

    db = get_db()
    cursor = db.cursor()

    cursor.execute(Q.UPDATE_MEDIA_LINK, (link, media_id))

    db.commit()
    cursor.close()
    db.close()
    return jsonify(message="Link updated successfully", link=link, media_id=media_id)


# ---- Routes ----
@app.route("/")
def index():
    rows = Row_Extraction_and_Update()
    return render_template(
        "index.html",
        rows=rows,
        toggle_on=session.get("toggle", False),
    )

@app.route("/toggle", methods=["POST"])
def toggle():
    session["toggle"] = not session.get("toggle", False)
    return jsonify(state=session["toggle"])

@app.route("/convert", methods=["POST"])
def convert():
    conv_type = request.form.get("conversion_type")
    media_url = request.form.get("media_url")
    notes = request.form.get('notes', request.form.get('media_notes'))

    file = request.files.get("file")

# ---------- URL branch: YouTube / Twitter / Instagram / TikTok / Facebook / *Including Reddit soon XD* ----------
    media_range = ["reddit_to_mp4", "youtube_to_mp4", "twitter_to_mp4", "instagram_to_mp4", "tiktok_to_mp4", "facebook_to_mp4", "linkedin_to_mp4"]

    if conv_type in media_range:
        
        if not media_url:
            return jsonify(error="No URL provided"), 400
        try:
            if conv_type in media_range:
                output_path = media_to_mp4(media_url, OUTPUT_DIR)
            filename = os.path.basename(output_path)

        except Exception as e:
            print(f"URL Download Error: {e}")
            return jsonify(error=str(e)), 500

        db_collector = {
            "file_name":      filename,
            "media_link":     media_url,
            "date_of_creation": datetime.now(),
            "notes":          notes,
            "stored_at":      output_path,
            "converted_at":   datetime.now(),
            "file_size_mb":   os.path.getsize(output_path) / (1024 * 1024),
            "output_path":    OUTPUT_DIR,
            "media_type":     "mp4",
            "media_name":     conv_type.split("_")[0] if conv_type in media_range else None,
        }

        Store_Submit_Data(db_collector)
        return jsonify(ok=True, output=filename)

# ---------- File-upload branch ----------
    if not file or file.filename == '':
        return jsonify(error="No file uploaded"), 400

    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_DIR, filename)
    file.save(input_path)

    try:
        if conv_type == "mp3_txt":
            output_filename = filename.rsplit('.', 1)[0] + ".txt"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            text = mp3_to_txt(input_path)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(text)

        elif conv_type == "mp4_mp3":
            output_filename = filename.rsplit('.', 1)[0] + ".mp3"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            mp4_to_mp3(input_path, output_path)

        elif conv_type == "pdf_epub":
            output_filename = filename.rsplit('.', 1)[0] + ".epub"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            pdf_to_epub(input_path, output_path)

        elif conv_type == "heic_png":
            output_filename = filename.rsplit('.', 1)[0] + ".png"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            heic_to_png(input_path, output_path)
        
        elif conv_type == "webp_png":
            output_filename = filename.rsplit('.', 1)[0] + ".png"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            webp_to_png(input_path, output_path)
        
        elif conv_type == "avif_png":
            output_filename = filename.rsplit('.', 1)[0] + ".png"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            avif_to_png(input_path, output_path)
        
        elif conv_type == "m4a_mp3":
            output_filename = filename.rsplit('.', 1)[0] + ".mp3"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            m4a_to_mp3(input_path, output_path)
        
        elif conv_type == "flac_mp3":
            output_filename = filename.rsplit('.', 1)[0] + ".mp3"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            flac_to_mp3(input_path, output_path)

        elif conv_type == "mov_mp4":
            output_filename = filename.rsplit('.', 1)[0] + ".mp4"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            convert_mov_to_mp4(input_path, output_path)

        elif conv_type == "mkv_mp4":
            output_filename = filename.rsplit('.', 1)[0] + ".mp4"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            mkv_to_mp4(input_path, output_path)
            
        elif conv_type == "webm_mp4":
            output_filename = filename.rsplit('.', 1)[0] + ".mp4"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            webm_to_mp4(input_path, output_path)

        else:
            return jsonify(error="Invalid conversion type"), 400

        db_collector = {
            "file_name":        output_filename,
            "media_link":       None,
            "date_of_creation": datetime.now(),
            "notes":            notes,
            "stored_at":        output_path,
            "converted_at":     datetime.now(),
            "file_size_mb":     os.path.getsize(output_path) / (1024 * 1024),
            "output_path":      OUTPUT_DIR,
            "media_type":       {"mp3_txt": "txt", "mp4_mp3": "mp3", "pdf_epub": "epub", "heic_png": "png", "webp_png": "png", "avif_png": "png", "m4a_mp3": "mp3", "flac_mp3": "mp3", "mov_mp4": "mp4", "mkv_mp4": "mp4", "webm_mp4": "mp4"}[conv_type],
        }

        Store_Submit_Data(db_collector)
        return jsonify(ok=True, output=output_filename)

    except Exception as e:
        print(f"Conversion Error: {e}")
        return jsonify(error=str(e)), 500

# Music detection route
@app.route("/detect_song/<id>", methods=["POST"])
def detect_song(id):
    # get output by id

    db = get_db()
    cursor = db.cursor()
    cursor.execute(Q.GET_OUTPUT_BY_MEDIA_ID, (id,))
    output = cursor.fetchone()

    file_path = output[0]

    song_result = asyncio.run(identify_song(output[0]))
    return jsonify(song=song_result)

