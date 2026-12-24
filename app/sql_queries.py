SELECT_CONVERSION_ROWS = """
        SELECT media.media_id,
               media.file_name,
               media.media_link,
               conversion.file_size_mb,
               conversion.output_path,
               conversion.converted_at,
               media.notes
        FROM conversion
        INNER JOIN media ON media.media_id = conversion.media_id;
        """

INSERT_MEDIA_TYPE = "INSERT INTO media_type (type_name) VALUES (%s)"

INSERT_MEDIA = """
        INSERT INTO media (type_id, file_name, media_link, date_of_creation, notes, stored_at)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

INSERT_CONVERSION = """
        INSERT INTO conversion (media_id,output_path, converted_at, file_size_mb)
        VALUES (%s, %s, %s, %s)
        """

SELECT_FILE_NAME_BY_MEDIA_ID = """
        SELECT file_name FROM media WHERE media_id = %s
        """

DELETE_CONVERSION_BY_TYPE_ID = """
        DELETE FROM conversion  WHERE media_id IN 
        (SELECT media_id FROM media WHERE type_id = %s)
        """

DELETE_MEDIA_BY_TYPE_ID = """
        DELETE FROM media 
        WHERE type_id = %s
        """

DELETE_MEDIA_TYPE_BY_TYPE_ID = """
        DELETE FROM media_type WHERE type_id = %s
        """

UPDATE_MEDIA_NOTES = """
        UPDATE media SET notes = %s WHERE media_id = %s
        """

UPDATE_MEDIA_LINK = """
        UPDATE media SET media_link = %s WHERE media_id = %s
        """

GET_OUTPUT_BY_MEDIA_ID = """
        SELECT CONCAT(c.output_path, '/', m.file_name) AS Full_Path
        FROM media m
        INNER JOIN conversion c ON m.media_id = c.media_id
        WHERE m.media_id = %s;
        """