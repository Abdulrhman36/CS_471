from . import views
from django.urls import path

urlpatterns = [
    # path('', views.index),
    # path('index2/<int:val1>', views.index2),
    # path('<int:bookID>/', views.viewbook, name='viewbook'),
    path('', views.index, name= "books.index"),
    path('list_books/', views.list_books, name= "books.list_books"),
    path('search', views.search, name="books.search"),
    path('html5/links', views.html5_links, name="books.html5_links"),
    path('simple/query', views.simple_query, name="books.simple/query"),
    path('complex/query', views.complex_query, name="books.complex/query"),
    path('html5/text/formatting', views.html5_text_formatting, name="books.html5_text_formatting"),
    path('html5/listing', views.html5_listing, name="books.html5_listing"),
    path('html5/tables', views.html5_tables, name="books.html5_tables"),
    path('<int:bookID>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    #lab-8
    path('lab8/task1/', views.task1, name="books.lab8/task1"),
    path('lab8/task2/', views.task2, name="books.lab8/task2"),
    path('lab8/task3/', views.task3, name="books.lab8/task3"),
    path('lab8/task4/', views.task4, name="books.lab8/task4"),
    path('lab8/task5/', views.task5, name="books.lab8/task5"),
]