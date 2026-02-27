"""
URL configuration for technova_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from blog.views import home, post_detail, about, contact,category_list,category_detail,update_category,delete_category

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('post/<int:id>/', post_detail, name='post_detail_url'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('category_list/', category_list, name='category_list_url'),
    path('<int:id>/',category_detail, name='category_detail'),
    path('<int:id>/update/',update_category, name='update_category'),
    path('<int:id>/delete/', delete_category, name='delete_category'),

    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

