class Place:
    last = None
    def __init__(self, n):
        self.name = n
        # type(self.last) returns the class per se, so you can type(self.last).last
        self.then = Place.last 
        Place.last = self

    def print_history(self):
        print(self.name)
        if self.then is not None:
            self.then.print_history()

class Letter:
    def __init__(self, contents: str):
        self.contents = contents
        self.sent = False

    def send(self):
        if self.sent:
            # print use __str__ method
            print(self, 'was already sent.')
        else:
            print(self, 'has been sent.')
            self.sent = True
            """ The display format of this return value evaluated in the interactive session invoke __repr__ method
            If the method is commented, display format will be different
            """
            return Letter(self.contents.upper())

    def __repr__(self):
        return f'Letter({repr(self.contents)})'

    def __str__(self):
        return f'Oops! Letter({repr(self.contents)})'

class Numbered(Letter):
    number = 0
    def __init__(self, contents):
        super().__init__(contents)
        self.number = Numbered.number
        Numbered.number += 1

    def __repr__(self):
        return f'#{self.number}: {super().__repr__()}'

"""See disc7 and corresponding website pages for more interesting cases"""
