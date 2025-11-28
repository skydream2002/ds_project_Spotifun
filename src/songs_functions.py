import Artist_Repo
from Data_Structures import HashMap
import Song
from rating import add_rating

artists = Artist_Repo.artists_map

all_songs_by_id = HashMap()
all_songs_by_name = HashMap()

def addms_song(name, artist_name, year, rating, content):
    new_id = all_songs_by_id.size() + 1
    song = Song(new_id, name, artist_name, year, rating, content)
    all_songs_by_id.insert(new_id, song)
    all_songs_by_name.insert(name.lower(), song)
    add_rating(song)

    music_artist = artists.get(new_id)
    music_artist.add_song(song)
    print("song added.")

def findms_song(music_name):
    return all_songs_by_name.get(music_name)


def searchw(artist_id, music_id, word):
    artist_id = int(artist_id)
    music_id = int(music_id)

    artist = Artist_Repo.finds_artist(artist_id)
    song = artist.get_song(music_id)
    if artist is None:
        print("artist not found")
        return

    if song is None:
        print("song not found")
        return

    words = song.content.lower().split()
    target = word.lower()

    positions = []

    for i, w in enumerate(words):
        if w == target:
            positions.append(i) 

    if not positions:
        print("word not found")
        return
    return positions




def countw(artist_id, music_id, word):
    artist_id = int(artist_id)
    music_id = int(music_id)
    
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
        if i == word.lower():
            count += 1
    return count

