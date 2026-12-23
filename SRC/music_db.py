import sqlite3

DB_NAME = "Album.db"

# Create Table
def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()

def create_table():
    query = '''
    CREATE TABLE IF NOT EXISTS albums(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    artist TEXT NOT NULL,
    musics INTEGER NOT NULL,
    cover TEXT)
    '''    

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

create_table()

# Add An Album To The Data Base
def add_album(name, artist, musics, cover):
    query = '''
    INSERT INTO albums (name, artist, musics, cover)
    VALUES(?, ?, ?, ?)
    '''

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (name, artist, musics, cover))
    conn.commit()
    conn.close()

# add_album("Ruby", "Jennie", 15, "https://sl.bing.net/cOiJqH33IbI")
# add_album("GTA VI: The Album", "GTA VI", 34, "https://sl.bing.net/cr4k6FkCecu")
# add_album("Sour", "Olivia Rodrigo", 11, "https://sl.bing.net/jCMehDpWHCK")
# add_album("you seem pretty sad for a girl so in love", "Olivia Rodrigo", 13, "https://sl.bing.net/fFNfQrGbtCu")

# Get All The Albums Information
def get_all_albums():
    query = "SELECT * FROM albums"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query).fetchall()
    conn.close()
    return row

# print(get_all_albums())

# Get Album By ID
def get_album_id(id):
    query = "SELECT * FROM albums WHERE id = ?"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (id, )).fetchone()
    conn.commit()
    conn.close()
    return row

# print(get_album_id(1))

# Get Album By Albums Name
def get_album_by_name(name): 
    query = "SELECT * FROM albums WHERE name = ?"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (name, )).fetchone()
    conn.commit()
    conn.close()
    return row

# print(get_album_by_name("Ruby"))

# Get Album By Artists name
def get_album_by_artist(artist):
    query = "SELECT * FROM albums WHERE artist = ?"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (artist, )).fetchall()
    conn.commit()
    conn.close()
    return row

# print(get_album_by_artist("Olivia Rodrigo"))

# Update Albums Information
def update_album(id, name, artist, musics, cover):
    query = '''
    UPDATE albums
    SET name = ?, artist = ?, musics = ?, cover = ?
    WHERE id = ?
    '''

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    row = cursor.execute(query, (name, artist, musics, cover, id)).rowcount
    conn.commit()
    conn.close()
    return row

# update_album(1, "Ruby jane", "Jennie", 15, "https://sl.bing.net/cOiJqH33IbI")

# Delete Album By ID
def delete_album(id):
    query = "DELETE FROM albums WHERE id = ?"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (id, ))
    conn.commit()
    conn.close()

# delete_album(2)