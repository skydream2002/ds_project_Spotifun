from Data_Structures import HashMap
import Playlist
import songs_functions as sf

playlists = HashMap()

def addp_playlist(playlist_id, playlist_name):
    playlist_id = int(playlist_id)
    new_playlist = Playlist.Playlist(playlist_id, playlist_name)
    playlists.insert(playlist_id, new_playlist)
    print("playlist created.")

def addmp_music(music_id, playlist_id):
    playlist_id = int(playlist_id)
    music_id = int(music_id)

    playlist = playlists.get(playlist_id)
    if not playlist:
        print("Playlist not found")
        return
    
    music = sf.all_songs_by_id.get(music_id)
    if not music:
        print("music with this id not found")
        return
    playlist.add_song(music)
    print("music added to playlist")

def searchp_playlist(playlist_id):
    playlist_id = int(playlist_id)

    playlist = playlists.get(playlist_id)
    if not playlist:
        return None
    return playlist

def searchmp_music(playlist_id, music_id):
    playlist_id = int(playlist_id)
    music_id = int(music_id)

    playlist = playlists.get(playlist_id)
    if not playlist:
        return None
    
    songs = playlist.get_songs()
    if not songs:
        return None
    
    music = songs.get(music_id)
    return music

def delmp_music (playlist_id, music_id):
    playlist_id = int(playlist_id)
    music_id = int(music_id)

    playlist = playlists.get(playlist_id)
    if not playlist:
        print("Playlist not found")
        return
    
    songs = playlist.get_songs()
    if not songs:
        print("No songs in this playlist")
        return
    
    songs.insert(music_id, None)
    print("music deleted")

def showp(playlist_id):
    playlist_id = int(playlist_id)

    playlist = playlists.get(playlist_id)
    if not playlist:
        print("Playlist not found")
        return

    songs_map = playlist.get_songs()
    if not songs_map:
        print("No songs in this playlist")
        return

    songs_list = []
    for bucket in songs_map.bucket:
        node = bucket
        while node:
            if node.value is not None:
                songs_list.append(node.value)
            node = node.next

    songs_list.sort(key=lambda s: s.get_year())

    if not songs_list:
        print("playlist is empty.")
        return

    for song in songs_list:
        print(f"song id:{song.get_id()} - song name:{song.get_name()} song year: ({song.get_year()})\n")


