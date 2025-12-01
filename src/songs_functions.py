import Artist_Repo
from Data_Structures import HashMap
import Song
from Rating import add_rating

artists = Artist_Repo.artists_map

all_songs_by_id = HashMap()
all_songs_by_name = HashMap()

def addms_song(name, artist_name, year, rating, content):
    new_id = all_songs_by_id.size() + 1
    song = Song.Song(new_id, name, artist_name, year, rating, content)
    all_songs_by_id.insert(new_id, song)
    all_songs_by_name.insert(name.lower(), song)
    add_rating(song)

    music_artist = artists.get(artist_name)
    if music_artist is not None:
        music_artist.add_song(song)
        print("song added.")
    else:
        print("atrist not found")


def findms_song(music_name):
    return all_songs_by_name.get(music_name)

# def delms(artist_id, music_id):



def searchw(artist_id, music_id, word):
    artist_id = int(artist_id)
    music_id = int(music_id)

    artist = Artist_Repo.finds_artist(artist_id)
    if artist is None:
        print("artist not found")
        return

    song = artist.get_song(music_id)
    if song is None:
        print("song not found")
        return

    full_text = song.get_content()

    target = word.lower()
    text_lower = full_text.lower()

    start = text_lower.find(target)

    if start == -1:
        print("word not found")
        return

    end = start + len(target) - 1

    return (start, end)





def countw(artist_id, music_id, word):
    artist_id = int(artist_id)
    music_id = int(music_id)

    artist = Artist_Repo.finds_artist(artist_id)
    if artist is None:
        print("artist not found")
        return

    music = artist.get_song(music_id)
    if music is None:
        print("song not found")
        return

    text = music.get_content().lower()
    word = word.lower()

    count = 0
    start = 0

    while True:
        pos = text.find(word, start)
        if pos == -1:
            break

        count += 1
        start = pos + 1 

    return count



