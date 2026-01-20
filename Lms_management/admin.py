from django.contrib import admin

# Register your models here.
from Lms_management.models import Author, Book, Borrower, Loan, Review, Booking, Contact

admin.site.register(Author)
admin.site.register( Book)
admin.site.register(Borrower)
admin.site.register(Loan)
admin.site.register( Review)
admin.site.register(Booking)
admin.site.register(Contact)