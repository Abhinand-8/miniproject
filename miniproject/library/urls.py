from django.urls import path
from library import views

urlpatterns=[
    path('',views.home,name='home'),
    path('login',views.login,name='login'),
    path("adminhome",views.adminhome,name="adminhome"),
    path("adminlogin",views.adminlogin,name="adminlogin"),    
    path('logout',views.logout,name="logout"),
    path("addcat",views.addcat,name="addcat"),
    path("addcov",views.addcov,name="addcov"),
    path('viewcat',views.viewcat,name='viewcat'),
    path('viewcov',views.viewcov,name='viewcov'),
    path('editcov/<int:id>', views.editcov, name='editcov'),
    path('editcat/<int:id>', views.editcat, name='editcat'),
    path('stock',views.stock,name='stock'),
    path('viewstock',views.viewstock,name='viewstock'),
    path('editstock/<int:id>', views.editstock, name='editstock'),
    path('deletestock/<int:id>', views.deletestock, name='deletestock'),
    path('viewstud',views.viewstud,name='viewstud'),
    path('viewbookings',views.viewbookings,name='viewbookings'),
    path('accept/<int:id>', views.accept, name='accept'),
    path('user_name',views.user_name,name='user_name'),
    path('verify',views.verify,name='verify'),
    path('resetpass',views.resetpass,name='resetpass'),
    path('cmn',views.cmn,name="cmn"),
    path('forgotadmin',views.forgotadmin,name='forgotadmin'),
    path('verifyadmin',views.verifyadmin,name='verifyadmin'),
    path('resetadminpass',views.resetadminpass,name='resetadminpass')

]