class Artist:
    def __init__(self, id, name):
        self.__id = id
        self.__name = name
        self.__songs = []
    
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_songs(self):
        return self.__songs

