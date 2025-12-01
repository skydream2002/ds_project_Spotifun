from Data_Structures import HashMap

class Artist:
    def __init__(self, id, name):
        self.__id = id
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
        print(f"id: {self.__id} -- name: {self.__name}\nsongs:", end=" ")
        for bucket in self.__songs.bucket:
            node = bucket
            while node:
                if node.value is not None:
                    
                    print(node.value.get_name(), end=" ")
                node = node.next
        print()


