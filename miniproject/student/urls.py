from django.urls import path
from student import views
urlpatterns = [
    path('studentregister',views.studentregister,name='studentregister'),
    path("studenthome",views.studenthome,name='studenthome'),
    path('viewbooks',views.viewbooks,name='viewbooks'),
    path('viewprof',views.viewprof,name='viewprof'),
    path('editprof/<int:id>',views.editprof,name='editprof'),
    path('booking/<int:id>',views.booking,name="booking"),
    path('viewbooking',views.viewbooking,name='viewbooking'),
    path('returnbook/<int:id>',views.returnbook,name="returnbook"),
    path('reset', views.reset, name='reset'),
]