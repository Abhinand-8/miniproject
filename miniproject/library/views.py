from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import lib,category,cover,book
from student.models import bookings, register
# Create your views here.


def home(request):
    return render(request,"common/home.html")
def adminhome(request):
    return render(request,"library/adminhome.html")


def login(request):
    if 'id' in request.session and 'role' in request.session:
        if request.session['role']=='library':
            return redirect('adminhome')
        else:
            return redirect("studenthome")
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        admin1=lib.objects.filter(username=username,password=password).first()
        std1=register.objects.filter(username=username,password=password).first()
        if admin1:
            request.session['id']=admin1.id
            request.session['role']='library'
            messages.info(request,"login successfull...")
            return redirect("adminhome")
        elif std1:
            request.session['id']=std1.id
            request.session['role']='student'
            messages.info(request,"login successfull...")

            return redirect("studenthome")
        else:
            messages.info(request,'invalid credintiol')
            
        
    return render(request,'common/login.html')



def adminlogin(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        a=lib.objects.create(username=username,password=password)
        a.save()
    return render(request,'common/adminlogin.html')

def logout(request):
    if 'id' in request.session:
        request.session.flush()
        messages.info(request,"logout..")
    return redirect(home)

def addcat(request):
    if request.method=='POST':
        categoryname=request.POST['categoryname']
        c=category.objects.create(categoryname=categoryname)
        c.save()
    return render(request,'library/addcat.html')
    
def addcov(request):
    if request.method=='POST':
        ctype = request.POST['ctype']
        b=cover.objects.create(ctype=ctype)
        b.save()
    return render(request,'library/addcov.html')

def viewcat(request):
    ct=category.objects.all()
    return render(request,'library/viewcat.html',{'cat':ct})
        
def viewcov(request):
    co=cover.objects.all()
    return render(request,'library/viewcov.html',{'cov':co})

def editcov(request,id):
    b=get_object_or_404(cover,id=id)
    if request.method =="POST":
      ctype=request.POST['ctype']
      b.ctype=ctype
      b.save()
      messages.info(request,"updated ")
      return redirect("adminhome")
    b=cover.objects.filter(id=id)
    l={'b':b}
    HttpResponse('updated')
    return render(request,'library/editcov.html',l) 

def editcat(request,id):
    k=get_object_or_404(category,id=id)
    if request.method =="POST":
      categoryname=request.POST['categoryname']
      k.categoryname=categoryname
      k.save()
      messages.info(request,"updated ")
      return redirect("adminhome")
    k=category.objects.filter(id=id)
    l={'b':k}
    return render(request,'library/editcat.html',l) 

def stock(request):
    v=category.objects.all()
    x=cover.objects.all()
    if request.method =="POST":
        name=request.POST['name']
        author=request.POST['author']
        cover_pic=request.FILES['cover_pic']
        num_of_cpy=request.POST['num_of_cpy']
        co_id=request.POST['ctype']
        ca_id=request.POST['categoryname']
        n=book(name=name,author=author,cover_pic=cover_pic,num_of_cpy=num_of_cpy,co_id_id=co_id,ca_id_id=ca_id)
        n.save()
        messages.success(request,'successfull...')
    p={'v':v,"x":x}    
    return render(request,'library/stock.html',p)

def viewstock(request):
    n=book.objects.all()
    return render(request,'library/viewstock.html',{'n':n})

def editstock(request ,id):
    k=get_object_or_404(book,id=id)
    v=category.objects.all()
    x=cover.objects.all()
    if request.method =="POST":
        name=request.POST['name']
        author=request.POST['author']
        cover_pic=request.FILES['cover_pic']
        num_of_cpy=request.POST['num_of_cpy']
        co_id=request.POST['ctype']
        ca_id=request.POST['categoryname']
        k.name=name
        k.author=author
        k.cover_pic=cover_pic
        k.num_of_cpy=num_of_cpy
        k.co_id_id=co_id
        k.ca_id_id=ca_id
        k.save()
        return redirect (viewstock)
    k=book.objects.filter(id=id)
    m={'l':k,'v':v,"x":x}
    return render(request,'library/editstock.html',m)
    

def deletestock(request,id):
    book.objects.filter(id=id).delete()
    return redirect('viewstock')


def viewstud(request):
    n=register.objects.all()
    return render(request,'library/viewstud.html',{'n':n})

def viewbookings(request):
    bb=bookings.objects.all()
    return render(request, 'library/viewbookings.html',{'b':bb})

def accept(request,id):
    accept_book = get_object_or_404(bookings, id=id)
    accept_book.status = "Accepted"
    accept_book.save()
    returned_book = get_object_or_404(book,id=accept_book.book_id_id)
    copis=returned_book.num_of_cpy
    returned_book.num_of_cpy=copis+1
    returned_book.save()
    return redirect(viewbookings)


def user_name(request):
    if request.method == 'POST':
        username = request.POST['username']
        u_name = register.objects.filter(username=username).first()
        if u_name:
            request.session['reset_id'] = u_name.id  
            return redirect(verify)
        else:
            messages.info(request, 'invalid username')
    return render(request, 'common/user_name.html')


def verify(request):
    if request.method == 'POST':
        name = request.POST['name']
        address = request.POST['address']
        user_id = request.session.get('reset_id')
        v = register.objects.filter(id=user_id, name=name, address=address).first()
        if v:
            return redirect(resetpass)
        else:
            messages.info(request, 'invaid credentials...')
    return render(request, 'common/verify.html')


def resetpass(request):
    if request.method == 'POST':
        new_pass = request.POST['new_pass']
        confirm_pass = request.POST['confirm_pass']
        if new_pass == confirm_pass:
            user_id = request.session.get('reset_id')
            if user_id:
                register.objects.filter(id=user_id).update(password=confirm_pass)
                messages.info(request, "password changed successfully...")
                return redirect('login')
            else:
                return redirect(user_name)
        else:
            messages.error(request, "Passwords do not match. Please try again.")
            return redirect(resetpass)
    return render(request, 'common/resetpass.html')

def cmn(request):
    return render(request,'common/cmnh.html')

def forgotadmin(request):
    if request.method == 'POST':
        username = request.POST['username']
        u_name = lib.objects.filter(username=username).first()
        if u_name:
            request.session['reset_id'] = u_name.id  
            return redirect(verifyadmin)
        else:
            messages.info(request, 'invalid username')
    return render(request, 'common/forgotadmin.html')


def verifyadmin(request):
    if request.method == 'POST':
        username = request.POST['username']
        user_id = request.session.get('reset_id')
        v = lib.objects.filter(id=user_id, username=username ).first()
        if v:
            return redirect(resetadminpass)
        else:
            messages.info(request, 'invaid credentials...')
    return render(request, 'common/verifyadmin.html')


def resetadminpass(request):
    if request.method == 'POST':
        new_pass = request.POST['new_pass']
        confirm_pass = request.POST['confirm_pass']
        if new_pass == confirm_pass:
            user_id = request.session.get('reset_id')
            if user_id:
                lib.objects.filter(id=user_id).update(password=confirm_pass)
                messages.info(request, "password changed successfully...")
                return redirect('login')
            else:
                return redirect(forgotadmin)
        else:
            messages.error(request, "Passwords do not match. Please try again.")
            return redirect(resetadminpass)
    return render(request, 'common/resetadminpass.html')