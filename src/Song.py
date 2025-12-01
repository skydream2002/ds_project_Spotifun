class Song:
    def __init__(self, id, name, artist_name, year, rating, content):
        self.__id = id
        self.__name = name
        self.__artist_name = artist_name
        self.__year = year
        self.__rating = rating
        self.__content = content
    
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_artist_name(self):
        return self.__artist_name
    def get_year(self):
        return self.__year
    def get_rating(self):
        return self.__rating
    def get_content(self):
        return self.__content
    
    def to_string(self):
        print(f"id : {self.__id} -- name : {self.__name} -- year : {self.__year} -- rating : {self.__rating} -- content : {self.__content}")