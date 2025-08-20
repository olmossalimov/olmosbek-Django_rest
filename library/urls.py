from django.urls import path
from .views import BookListApiView, Bookdetailapiview, BookDeleteApiViev, BookUpdateApiViev, BookCreateApiViev, BookMixedApiViev

urlpatterns = [
    path('kitoblar/', BookListApiView.as_view()),
    path('kitob/<int:pk>/', Bookdetailapiview.as_view()),
    path('kitob/delete/<int:pk>/', BookDeleteApiViev.as_view()),
    path('kitob/update/<int:pk>/', BookUpdateApiViev.as_view()),
    path('kitob/create/', BookCreateApiViev.as_view()),
    path('kitob/mix/<int:pk>/', BookMixedApiViev.as_view())
]