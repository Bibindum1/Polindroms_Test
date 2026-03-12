class StringUtils:

    VOWELS = 'aeiou'

    def __init__(self, string=None):
        self.is_done = False
        if string is None:
            self.string = input('Введите строку')
        else:
            self.string = string
        self.counter = 0

    @classmethod
    def is_palindrome(cls, string):
        if not string:
            return False

        clean_text = ''
        for char in string:
            if char.isalnum():
                clean_text += char.lower()

        return clean_text == clean_text[::-1]

    def count_vowels(self, string):
        if not string:
            return 0

        count = 0
        for char in string.lower():
            if char in self.VOWELS:
                count += 1
        return count

    @classmethod
    def reverse(cls, string):
        if not string:
            return ''
        return string[::-1]

    def complete(self):
        self.is_done = True

    def reopen(self):
        self.is_done = False
