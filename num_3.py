import re
import csv

database = []

with open('task3.txt') as file:
    text = file.readline()

lines = re.findall(r'.*? .*? .*? .*? .*? ', text)

user_id_key = re.compile(r' (\d+) | (\d+)$|^(\d+) |^(\d+)$')
mail_key = re.compile(r'[^ ]+@[^ ]+\.[^ ]+')
name_key = re.compile(r'\b[A-Z][a-z]+\b')
address_key = re.compile(r'https?:[^ ]+\.[^ ]+')
date_key = re.compile(r'\d\d\d\d-\d\d-\d\d')

for line in lines:
    user_id = re.search(user_id_key, line).group().strip()
    mail = re.search(mail_key, line).group()
    name = re.search(name_key, line).group()
    address = re.search(address_key, line).group()
    date = re.search(date_key, line).group()

    row = dict()
    row['ID'] = user_id
    row['name'] = name
    row['mail'] = mail
    row['date'] = date
    row['address'] = address

    database.append(row)


with open('task.csv', 'w') as csv_file:
    fieldnames = ['ID', 'name', 'mail', 'date', 'address']
    table = csv.DictWriter(csv_file, fieldnames=fieldnames)

    table.writeheader()
    table.writerows(database)
