from Data_Structures import SparseSet
import Artist
from Data_Structures import HashMap
artists = SparseSet(100)
artists_map = HashMap()

def adds_artist(id, name):
    id = int(id)
    if id >= 100:
        print("invalid artist id")
        return

    if artists.sparse[id] != -1 and artists.sparse[id] < artists.size:
        print("artist already exists")
        return

    if artists.size >= 100:
        print("100 Artists exists.")
        return

    new_artist = Artist.Artist(id, name)

    index = artists.size
    artists.dense[index] = new_artist
    artists.sparse[id] = index
    artists.size += 1

    artists_map.insert(name.lower(), new_artist)

    print("artist added")

def dels_artist(id):
    id = int(id)
    if id >= 100 or id < 0:
        print("invalid artist id")
        return
    
    index = artists.sparse[id]
    if index == -1 or index >= artists.size:
        print("artist not found")
        return
    
    artist_obj = artists.dense[index]
    artist_name = artist_obj.get_name().lower()
    artists_map.delete(artist_name)
    
    last_index = artists.size - 1
    last_artist = artists.dense[last_index]

    artists.dense[index] = last_artist
    artists.sparse[last_artist.get_id()] = index

    artists.dense[last_index] = None
    artists.sparse[id] = -1
    artists.size -= 1
    print("artist deleted.")

def finds_artist(id):
    id = int(id)
    if id >= 100 or id < 0:
        print("invalid artist id")
        return
    
    index = artists.sparse[id]
    if index == -1 or index >= artists.size:
        print("artist not found")
        return
    return artists.dense[index]

def prints_artists():
    if artists.size == 0:
        print("No artists available")
        return
    
    for i in range(artists.size):
        artist = artists.dense[i]
        print(f"id: {artist.get_id()}, name: {artist.get_name()}")

def cls_information():
    for i in range(100):
        artists.sparse[i] = -1
    
    for i in range(100):
        artists.dense[i] = None
    
    artists.size = 0

    print("all information cleared")
