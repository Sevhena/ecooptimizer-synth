class StringProcessor:
    @staticmethod
    def reverse_string(text):
        return text[::-1]

    @staticmethod
    def count_vowels(text):
        return sum(1 for char in text.lower() if char in "aeiou")

    @staticmethod
    def is_palindrome(text):
        return text == text[::-1]
