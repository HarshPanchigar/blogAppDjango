from django.contrib import admin
from django.urls import path , include
from . import views
from django.conf.urls.static import static
from django.conf import settings
from blogs import views as blogsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home , name='home'),
    path('category/', include('blogs.urls')),
    path('<slug:slug>/', blogsView.blogs , name='blogs'),

    #search endpoint
    path('blogs/search/',blogsView.search,name='search'),
    

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
