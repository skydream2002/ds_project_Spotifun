from Data_Structures import SparseSet
import Artist
artists = SparseSet(100)

def adds_artist(id, name):
    if id >= 100:
        print("invalid artist id")
        return

    if artists.sparse[id] != -1 and artists.sparse[id] < artists.size:
        print("artist already exists")
        return

    if artists.size >= 100:
        print("100 Artists exists.")
        return

    new_artist = Artist(id, name)

    index = artists.size
    artists.dense[index] = new_artist
    artists.sparse[id] = index
    artists.size += 1

    print("artist added")

def dels_artist(id):
    if id >= 100 or id < 0:
        print("invalid artist id")
        return
    
    index = artists.sparse[id]
    if index == -1 or index >= artists.size:
        print("artist not found")
        return
    
    last_index = artists.size - 1
    last_artist = artists.dense[last_index]

    artists.dense[index] = last_artist
    artists.sparse[last_artist.get_id()] = index

    artists.dense[last_index] = None
    artists.sparse[id] = -1
    artists.size -= 1
    
