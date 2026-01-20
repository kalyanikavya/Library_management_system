"""Lmsprjct URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from Lms_management import views
from Lmsprjct import settings

urlpatterns = [
    path('',views.page,name='page'),
    path('log',views.loginfun,name='log'),
    path('sign',views.registerfunction,name='sign'),
    path('logout/', views.logout_view, name='logout'),
    path('index',views.Index,name='index'),
    path('about',views.about,name='about'),
    path('book', views.bookfunction, name='book'),
    path('borrower',views.borrowerpage,name='borrower'),
    path('booking', views.bookingpage, name='booking'),
    path('loan',views.loan_list,name='loan'),
    path('review',views.review_list,name='review'),
    path('contact',views.contactpage,name='contact'),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
