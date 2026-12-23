import requests

# Get All Albums
def get_all():
    url = "http://127.0.0.1:8000/getall"
    respone = requests.get(url)

    if respone.status_code != 200:
        return "Error"
    else:
        respone = respone.json()
        return f"result : {respone}"

# Get Album By ID
def get_album_by_id(id):
    url = f"http://127.0.0.1:8000/get-album/{id}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return f"Result : {response}"

# Get Album By Name
def get_album_by_name(name):
    url = f"http://127.0.0.1:8000/get-album-name/{name}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return f"Results : {response}"

# Get Album By Artist 
def get_album_by_artist(artist):
    url = f"http://127.0.0.1:8000/get-album-by-artist/{artist}"
    respone = requests.get(url)

    if respone.status_code != 200:
        return "Error"
    else:
        response = respone.json()
        return f"Results : {response}"
# Add Album 
def add_album(name, artist, musics, cover):
    url = f"http://127.0.0.1:8000/add-album?name={name}&artist={artist}&musics={musics}&cover={cover}"    
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return f"Results : {response}"

# Update Album
def update_album(name, artist, musics, cover):
    url = f"http://127.0.0.1:8000/update-album?id=1&name={name}&artist={artist}&musics={musics}&cover={cover}"    
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return f"Results : {response}"

# Delete Album
def delete_album(id):
    url = f"http://127.0.0.1:8000/delete-album/{id}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return f"Result : {response}"

if __name__ == "__main__":
    #print(get_all())
    
    #print(get_album_by_id(3))
    
    #print(get_album_by_name("Ruby jane"))
    pass