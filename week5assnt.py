# class representing a book.

class Book:
    def __init__(self, title, author):
        
     self.title = title
     self.author = author

def read(self):
    return f"Reading the book '{self.title}' by {self.author}"


# child class
class EBook(Book):
    def __init__(self, title, author):
        super().__init__(title, author)
# parent construction
        self.file_size = file_size

# polymorphism

        def read(self):
            return f"Reading the eBook"
        "{self.title};" 
        "{self.author}; "
        "(size: {self.file_size}MB)"
    

    # Activity 2 Polymorphism

    class Lion:
        def move(self):
            return "Run"
        
        class Elephant:
            def move(self):
                return "Walk"
            
            for animal in [ Lion (), Elephant ()]:
                print(animal.move())