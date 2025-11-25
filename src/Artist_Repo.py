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
