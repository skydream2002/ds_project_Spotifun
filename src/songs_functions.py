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
    key = music_name.lower()
    song = all_songs_by_name.get(key)
    if song is None:
        return None

    try:
        artist_name = song.get_artist_name().lower()
        if Artist_Repo.artists_map.get(artist_name) is None:
            return None
    except Exception:
        return None

    return song

def delms(artist_id, music_id):
    artist_id = int(artist_id)
    music_id = int(music_id)

    artist = Artist_Repo.finds_artist(artist_id)
    if artist is None:
        return

    song = artist.get_song(music_id)
    if song is None:
        print("song not found")
        return

    # Remove from artist's song list
    songs_map = artist.get_songs()
    if songs_map:
        songs_map.delete(music_id)

    # Remove from global song maps
    all_songs_by_id.delete(music_id)
    try:
        all_songs_by_name.delete(song.get_name().lower())
    except Exception:
        pass

    # Remove from all playlists
    try:
        import Playlist_Repo as pl
        for bucket in pl.playlists.bucket:
            node = bucket
            while node:
                playlist = node.value
                if playlist is not None:
                    p_songs = playlist.get_songs()
                    if p_songs:
                        p_songs.delete(music_id)
                node = node.next
    except Exception:
        pass

    # Remove from broadcast history (rebuild stack without the song)
    try:
        import Broadcast_history as bh
        history = bh.history
        temp = []
        while not history.is_empty():
            m = history.pop()
            if m is None:
                continue
            if m.get_id() != music_id:
                temp.append(m)

        for m in reversed(temp):
            history.push(m)
    except Exception:
        pass

    # Remove from rating heaps
    try:
        import Rating as R
        R.min_heap.data = [n for n in R.min_heap.data if not (n.song and n.song.get_id() == music_id)]
        R.max_heap.data = [n for n in R.max_heap.data if not (n.song and n.song.get_id() == music_id)]
    except Exception:
        pass

    print("song deleted.")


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



