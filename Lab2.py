# TODO Найдите количество книг, которое можно разместить на дискете

disk = 1.44
book_pages = 100
strings = 50
symbols = 25
symbol_weigth = 4

disk_in_bytes = disk * 1024 * 1024
book_weigth = symbol_weigth * symbols * strings * book_pages

books_on_disk = disk_in_bytes // book_weigth

print(f"Количество книг, помещающихся на дискету: {books_on_disk:.0f}")
