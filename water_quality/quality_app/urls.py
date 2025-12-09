from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.home,name="home"),
    path('index/', views.index,name="index"),
    path('register/',views.register,name="register"),
    path('login/',views.login,name="login"),
    path('service/',views.service,name="service"),
    path('about/',views.about,name="about"),
    path('blog/',views.blog,name="blog"),
    path('feature/',views.feature,name="feature"),
    path('product/',views.product,name="product"),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

