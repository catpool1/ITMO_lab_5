import re

nums_key = re.compile(r'[0-9]+,[0-9]+|[0-9]+/[0-9]+|[0-9]+\.[0-9]+|[0-9]+')
words_key = re.compile(r'\b[aA-zZ]{6}\b|\b[aA-zZ]{8}\b|\b[аА-яЯ]{6}\b|\b[аА-яЯ]{8}\b')

nums = set()
words = set()

with open('task1-ru.txt', encoding='utf-8') as file:
    for line in file.readlines():
        found_nums = set(re.findall(nums_key, line))
        found_words = set(re.findall(words_key, line))

        nums.update(found_nums)
        words.update(found_words)


print(nums)
print(words)