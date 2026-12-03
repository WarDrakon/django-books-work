from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.BookListView.as_view(), name='product_list'),
    path('products/add/', views.BookCreateView.as_view(), name='product_add'),
    path('products/<int:pk>/', views.BookDetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/edit/', views.BookUpdateView.as_view(), name='product_edit'),
    path('products/<int:pk>/delete/', views.BookDeleteView.as_view(), name='product_delete'),
]
