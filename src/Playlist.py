from Data_Structures import HashMap
class Playlist:
    def __init__(self, playlist_id, name):
        self.__id = playlist_id
        self.__name = name
        self.__songs = HashMap()

    def add_song(self, song):
        self.__songs.insert(song.get_id(), song)

    def get_song(self, id):
        return self.__songs.get(id)

    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_songs(self):
        return self.__songs
    
    def to_string(self):
        print(f"id : {self.__id} -- name : {self.__name}\n")