from Data_Structures import Stack
import songs_functions as sf
import Artist_Repo

history = Stack()

def playm(artist_id, music_id):
    music_id = int(music_id)
    artist_id = int(artist_id)
    
    artist = Artist_Repo.finds_artist(artist_id)
    if artist is None:
        return
    
    music = artist.get_song(music_id)
    if not music:
        print("Music not found")
        return
    
    history.push(music)
    print(f"Playing: {music.get_name()}")

def undo_playm():
    last_played = history.pop()
    if not last_played:
        print("No previous music to undo.")
    else:
        print(f"Undo → now playing: {last_played.get_name()}")
