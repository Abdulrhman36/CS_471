from django.shortcuts import render
from django.db.models import Q, Avg, Count, Max, Min, Sum
from .models import Book
# Create your views here.

# def index4(request):
#     name = request.GET.get('name') or "world"
#     return render(request, 'bookmodule/index.html', {'name': name})

# def index2(request, val1=0): 
#     return render(request, 'bookmodule/index.html', {'val1': val1})

# def viewbook5(request, bookID):
#     book1 = {'id':123, 'title':'Python Programming', 'author':'John Doe'}
#     book2 = {'id':456, 'title':'Django for Beginners', 'author':'Jane Smith'}
#     target_book = None
#     if book1['id'] == bookID:
#         target_book = book1
#     if book2['id'] == bookID:
#         target_book = book2
#     context = {'book': target_book}
#     return render(request, 'bookmodule/show.html', context)

def index(request):
    return render(request, "bookmodule/index.html")
def list_books(request):
    return render(request, 'bookmodule/list_books.html')
def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        books = Book.objects.all()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item.title.lower():
                contained = True
            if not contained and isAuthor and string in item.author.lower():
                contained = True
            if contained:
                newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})
    return render(request, 'bookmodule/search.html')
def viewbook(request, bookID):
    return render(request, 'bookmodule/one_book.html')
def html5_links(request):
    return render(request, 'bookmodule/html5_links.html')
def html5_text_formatting(request):
    return render(request, 'bookmodule/html5_text_formatting.html')
def html5_listing(request):
    return render(request, 'bookmodule/html5_listing.html')
def html5_tables(request):
    return render(request, 'bookmodule/html5_tables.html')
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')
def simple_query(request):
    mybooks = Book.objects.all()
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})
def complex_query(request):
    mybooks=books=Book.objects.filter(author__isnull =
    False).filter(title__icontains='the').filter(edition__gte = 2).exclude(price__lte = 0)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')

#lab-8

def task1(request):
    return render(request, 'bookmodule/less_price.html', {'books': Book.objects.order_by('price')[:5]})
def task2(request):
    return render(request, 'bookmodule/higher_edition.html', {'books': Book.objects.order_by('edition')[:5]})
def task3(request):
    books = Book.objects.filter(
        ~Q(title__icontains='qu') & ~Q(author__icontains='qu')
    ).order_by('edition')[:5]
    return render(request, 'bookmodule/lower_edition.html', {'books': books})
def task4(request):
    return render(request, 'bookmodule/title_order.html', {'books': Book.objects.order_by('title')})
def task5(request):
    Books = {}
    Books['num_books'] = Book.objects.aggregate(num_books=Count('id'))['num_books']
    Books['total_price'] = Book.objects.aggregate(total_price=Sum('price'))['total_price']
    Books['avg_price'] = Book.objects.aggregate(avg_price=Avg('price'))['avg_price']
    Books['maximum_price'] = Book.objects.aggregate(maximum_price=Max('price'))['maximum_price']
    Books['minimum_price'] = Book.objects.aggregate(minimum_price=Min('price'))['minimum_price']
    return render(request, 'bookmodule/aggregation.html', {'books': Books})