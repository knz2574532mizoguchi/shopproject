from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreateShopView.as_view(), name='post'),
    path('post_done/',
         views.PostSuccessView.as_view(),
         name='post_done'),
    path('shops/<int:category>',
         views.CategoryView.as_view(),
         name = 'shops_cat'),
     path('photo-detail/<int:pk>',
          views.DetailView.as_view(),
          name = 'shops_detail'), 
]