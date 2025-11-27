from Data_Structures import HashMap
import Playlist
import songs_functions as sf

playlists = HashMap()

def addp_playlist(playlist_id, playlist_name):
    new_playlist = Playlist(playlist_id, playlist_name)
    playlists.insert(playlist_id, new_playlist)

def addmp_music(music_id, playlist_id):
    playlist = playlists.get(playlist_id)
    music = sf.all_songs_by_id.get(music_id)
    playlist.add_song(music)

def searchp_playlist(playlist_id):
    return playlists.get(playlist_id)

def searchmp_music(playlist_id, music_id):
    playlist = playlists.get(playlist_id)
    songs = playlist.get_songs()
    music = songs.get(music_id)
    return music

def delmp_music (playlist_id, music_id):
    playlist = playlists.get(playlist_id)
    songs = playlist.get_songs()
    songs.insert(music_id, None)
    print("music deleted")

# def showp(playlist_id):
#     playlist = playlists.get(playlist_id)
#     songs = playlist.get_songs()


