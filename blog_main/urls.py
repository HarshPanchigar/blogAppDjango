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
    path('blogs/<slug:slug>/', blogsView.blogs , name='blogs'),

    #search endpoint
    path('search/',blogsView.search,name='search'),

    #register endpoint
    path('register/' , views.register , name='register'),
    path('login/',views.login, name='login'),
    path('logout/',views.logout,name='logout'),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
