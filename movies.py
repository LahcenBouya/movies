import time

class Movie:
    def __init__(self, title, director, release, genre):
        self.title = title
        self.director = director
        self.release = release
        self.genre = genre
    def display_details(self):
        print(f"\ntitle:{self.title}")
        print(f"director:{self.director}")
        print(f"release:{self.release}")
        print(f"genre:{self.genre}\n")
    def update_director(self, new_director):
        self.director = new_director
    

movie1 = Movie("fear fils", "hindi", 2016, "scary")
movie2 = Movie("china", "lahcen", 2026, "story")
movie3 = Movie("usa", "younes", 2027, "money")

print("----------------MOVIES LIST----------------")

movie1.display_details()
movie2.display_details()
movie3.display_details()

print("changing movie directors..........")
time.sleep(3)
movie1.update_director("idiw")
movie2.update_director("rida")
movie3.update_director("lahcen")

movie1.display_details()
movie2.display_details()
movie3.display_details()
