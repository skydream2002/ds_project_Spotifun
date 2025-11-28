from Data_Structures import Stack
import songs_functions as sf

history = Stack()

def playm(artist_id, music_id):
    music_id = int(music_id)
    music = sf.all_songs_by_id.get(music_id)
    if not music:
        print("Music not found")
        return
    
    history.push(music)
    print(f"Playing: {music.name}")

def undo_playm():
    last_played = history.pop()
    if not last_played:
        print("No previous music to undo.")
    else:
        print(f"Undo → now playing: {last_played.name}")
