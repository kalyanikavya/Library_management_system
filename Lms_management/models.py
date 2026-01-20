from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    isbn = models.CharField('ISBN', max_length=13)
    publication_year = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField(default=0)
    available_copies = models.PositiveIntegerField(default=0)
    cover_image = models.ImageField(upload_to='books')

    def __str__(self):
        return self.title

class Borrower(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    member_since = models.DateField(auto_now_add=True)
    is_active_member = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrower = models.ForeignKey(Borrower, on_delete=models.CASCADE)
    loan_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)



class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrower = models.ForeignKey(Borrower, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    date_added = models.DateField(auto_now_add=True)

class Booking(models.Model):
    member_name = models.CharField(max_length=100)
    phone_number = models.IntegerField
    Email_id = models.EmailField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    def __str__(self):
        return self.member_name;


class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.IntegerField
    Email_id = models.EmailField()

    def __str__(self):
        return self.name;
