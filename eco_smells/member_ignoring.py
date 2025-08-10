# Class demonstrating the smell pattern
class StringProcessor:
    def __init__(self):
        self.unused_field = "This is never used"

    # Smelly method - instance method that doesn't use self
    def reverse(self, text):
        return text[::-1]

    # Smelly method - instance method that doesn't use self
    def count_vowels(self, text):
        return sum(1 for char in text.lower() if char in "aeiou")

    # Proper instance method using self
    def update_and_process(self, text):
        self.unused_field = text.upper()
        return self.unused_field


# Benchmarking class following the same pattern as other smells
class MemberIgnoringSmells:
    attr_text = "qXjKpDvFmWcLbNhGsYrTzVnPxQaEoMuIeZyBwRtSdUgOiHlJfAkCvNmGpBsXhDqYrTlVwKfZxPcOeUiJaMdSgNnFbLkHvGtRyDpWwQzXmAsVfCjJlKdHgEoPqNrTbYuMiOxLvFwSkGpDnHcJzQaVeRtByXmKoIsPlUdFgChJwNqMvTkSrYbOxZpGmLnVfDcHjWwAqEsKiBvYtNpXrFgUoLdJhCzMmVeGtPqYbXwNkSrDfHlJvAoUcZiBpMeQyTsFdKgLnVwHxJjCqRzDmGtYfPkSoUvBlNwAeXrMiQhDpFjKgLzVcTyBnHwMs"

    @classmethod
    def unecessary_instance_obj(cls):
        processor = StringProcessor()
        result = processor.reverse(cls.attr_text)
        return result

    @classmethod
    def necessary_instance_obj(cls):
        processor = StringProcessor()
        vowels = processor.count_vowels(cls.attr_text)
        processor.update_and_process(cls.attr_text)
        return vowels
