from Data_Structures import HashMap

class Artist:
    def __init__(self, id, name):
        self.__id = id
        self.__name = name
        self.__songs = HashMap()

    def add_song(self, song):
        self.__songs.insert(song.get_name().lower(), song)

    def get_song(self, name):
        return self.__songs.get(name.lower())
    
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_songs(self):
        return self.__songs

