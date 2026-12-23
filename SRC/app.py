from fastapi_offline import FastAPIOffline
from SRC import music_db

app = FastAPIOffline()

@app.get("/")
def get_home():
    return {"Message" : "Welcome to music world"}

@app.get("/getall")
def get_all_albums():
    al = music_db.get_all_albums()
    return {"Albums" : al}

@app.get("/get-album/{id}")
def get_album_by_id(id:int):
    al = music_db.get_album_id(id)

    if al:
        return {"Album" : al}
    else:
        return "Album not found"

@app.get("/get-album-name/{name}")
def get_album_by_name(name):
    al = music_db.get_album_by_name(name)

    if al:
        return {"Album" : al}
    else:
        return "Not found" 

@app.get("/get-album-by-artist/{artist}")
def get_album_by_artist(artist):
    al = music_db.get_album_by_artist(artist)

    if al:
        return {"Albums" : al}
    else:
        return "Not found"      

@app.post("/add-album")
def add_albums(name:str, artist:str, musics:int, cover:str):
    music_db.add_album(name, artist, musics, cover)
    return "Album added successfully"

@app.put("/update-album")
def update_album(id:int, name:str, artist:str, musics:int, cover:str):
    result = music_db.update_album(id, name, artist, musics, cover)

    if result > 0:
        return "Album updated successfullu"
    else:
        return "Album not found"

@app.delete("/delete-album/{id}")
def delete_album(id:int):
    music_db.delete_album(id)
    return "Album deleted successfully"