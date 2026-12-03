from django.db import migrations


BOOKS = [
    (1, "Looker", "Lebbie", 6.43, 2020),
    (2, "Last of Robin Hood, The", "Ardenia", 3.58, 2011),
    (3, "Silvestre", "Billie", 6.47, 2013),
    (4, "When a Man Loves a Woman", "Lenci", 9.38, 2020),
    (5, "No Direction Home: Bob Dylan", "Alexandra", 6.29, 2003),
    (6, "Only Son, The (Hitori musuko)", "Spike", 8.15, 2017),
    (7, "I'm Still Here", "Frazer", 6.47, 2005),
    (8, "La discrète", "Kris", 3.33, 2020),
    (9, "Holocaust", "Andy", 6.98, 2012),
    (10, "Eden", "Donovan", 4.77, 2012),
]


def add_books(apps, schema_editor):
    Book = apps.get_model("bookmodule", "Book")
    database = schema_editor.connection.alias

    for book_id, title, author, price, edition in BOOKS:
        Book.objects.using(database).get_or_create(
            id=book_id,
            defaults={
                "title": title,
                "author": author,
                "price": price,
                "edition": edition,
            },
        )


class Migration(migrations.Migration):
    dependencies = [
        ("bookmodule", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_books, migrations.RunPython.noop),
    ]
