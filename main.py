# 35. KITOB KUTUBXONASI
books = []

while True:
    c = input()
    if c == "add": books.append(input())
    if c == "find": print(input() in books)
    if c == "exit": break
