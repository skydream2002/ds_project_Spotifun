import Artist_Repo
from Data_Structures import HashMap
import Song

artists = Artist_Repo.artists_map

all_songs = HashMap()

def addms_song(name, artist_name, year, rating, content):
    new_id = all_songs.size() + 1
    song = Song(new_id, name, artist_name, year, rating, content)
    all_songs.insert(new_id, song)

    music_artist = artists.get(new_id)
    music_artist.add_song(song)

# def findms_song(music_name):


# def searchw(artist_id, music_id, word):


def countw(artist_id, music_id, word):
    artist = Artist_Repo.finds_artist(artist_id)
    music = artist.get_song(music_id)
    if artist is None:
        print("artist not found")
        return

    if music is None:
        print("song not found")
        return

    words = music.content.lower().split()
    count = 0
    for i in words:
        if i == word:
            count += 1
    return count

