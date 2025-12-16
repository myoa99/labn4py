import re

def process_text(text):
   
    word_pattern = re.compile(r'\b\w+\b')
    words = word_pattern.findall(text)

    longest_word = ""
    if words:
        longest_word = max(words, key=len)

   
    vowels_pattern = re.compile(r'[аеёиоуыэюяaeiou]', re.IGNORECASE)
    longest_word_without_vowels = vowels_pattern.sub('', longest_word)

    
    digits_only_pattern = re.compile(r'\b\d+\b')
    digits_words = digits_only_pattern.findall(text)


    latin_only_pattern = re.compile(r'\b[a-zA-Z]+\b')
    latin_words = latin_only_pattern.findall(text)

    words_with_only_digits_or_latin = digits_words + latin_words

    return longest_word_without_vowels, words_with_only_digits_or_latin

# Пример использования:
input_text = input()

longest_word_processed, specific_words = process_text(input_text)

print(f"Самое длинное слово после удаления гласных: '{longest_word_processed}'")
print(f"Слова, состоящие только из цифр или только из латинских букв: {specific_words}")
