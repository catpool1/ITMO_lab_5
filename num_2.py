import re

with open('task2.html', encoding='utf-8') as file:
    text = file.read()

    content = re.findall(r'content="(.*?)"', text)

    print(content)