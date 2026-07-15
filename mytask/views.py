from django.shortcuts import render, redirect #redirect is for go directly
from django.http import HttpResponse
from .models import * # * for all 
from .forms import RegisterForm # this is for register form (django form)
from django.contrib.auth import authenticate, login, logout

# Create your views here.

# home
def home(request):
    cate_data = Category.objects.all()
    blog_data = MyBlog.objects.all()
    context = {
    'title' : 'Home',
    'datas' : cate_data,
    'blogs' : blog_data,
    'current_cid': 'all',
    }
    return render(request, 'home.html', context)

# about
def about (request):
    # request is an object that contains all the information about the incoming HTTP request
    # return HttpResponse("Hello, this is the about page response from views!")
    context = {
        'title' : 'About'
    }
    return render(request, 'about.html', context)

# pricing
def pricing (request):
    context = {
        'title': 'Pricing',
        'standardPrice': '0',
        'businessPrice': '20',  # Spelled business correctly here
        'elitePrice': '45',
    }
    return render(request, 'pricing.html', context) 


# 1. View for creating a Category only
def create_category(request):
    if request.method == 'POST':
        cate_name = request.POST.get('category')
        if cate_name: # Make sure it's not empty
            Category.objects.create(category_name=cate_name)
        # Redirect back to the blog creation page so you see the new category in the dropdown
        return redirect('createblog') 
    
    return redirect('createblog')


# 2. View for creating a Blog Post only
def createblog(request):
    if request.method == 'POST':
        # Get data from form
        category_id = request.POST.get('blog_category') # Gets the ID from the dropdown
        title = request.POST.get('blog_title')
        content = request.POST.get('blog_content')
        date = request.POST.get('created_date')

        # Find the existing category using the ID selected in the dropdown
        selected_category = Category.objects.get(id=category_id)

        # Create the blog post linked to that existing category
        MyBlog.objects.create(
            category=selected_category,  
            title=title,
            post_body=content,
            created_date=date
        )
        return redirect('/') 

    # For GET requests: load all categories to display in the dropdown
    cate_data = Category.objects.all()
    context = {
        'datas': cate_data, 
    }
    return render(request, 'createblog.html', context)  

# Filter Blog function
def filter_blog(request):
    cid = request.GET.get('cid')
    cate_data = Category.objects.all()
    cat_obj = Category.objects.get(id=cid) #get is to get only one
    filtered_datas = MyBlog.objects.filter(category=cid) #filter is to get many
    context = {
        'title' : 'Home',
        'datas' : cate_data,
        'blogs' : filtered_datas,
        'current_cid': str(cid), # to check as str 
    }

    return render(request, 'home.html', context)

# detail blog
def detail_blog(request, blogid):
    blog = MyBlog.objects.get(id = blogid)
    context = {
        'blog' : blog
    }
    return render(request, 'blogdetail.html',context)

# edit blog
def edit_blog(request, blogid):
    blog = MyBlog.objects.get(id = blogid)
    if request.method == 'POST':
        title = request.POST.get('title')
        pbody = request.POST.get('post_body')
        blogs = MyBlog.objects.filter(id = blogid)
        blogs.update(title=title, post_body=pbody)
        # blog.save()
        return redirect('/')

    context = {
        'blog' : blog
    }
    return render(request, 'editblog.html',context)
        

# Day 6 >>>>>>>>>>> [authentication] with django forms <<<<<<<<<<<<<


# register
def register(request):
    form = RegisterForm() # RegisterFrom() is from forms.py and it is a class for register form
    if request.method == 'POST': # this is for when the form is submitted
        submit_form = RegisterForm(request.POST) # this is for when the form is submitted
        if submit_form.is_valid(): # this is for when the form is valid
            # 💡 ၁။ database ထဲကို တန်းမသိမ်းသေးဘဲ ခဏ စောင့်ခိုင်းထားမယ် (commit=False)
            user = submit_form.save(commit=False)
            
            # 💡 ၂။ User ရဲ့ Password ကို Django စနစ်နဲ့ အော်တို Hash လုပ်ခိုင်းလိုက်မယ်
            user.set_password(submit_form.cleaned_data['password'])
            
            # 💡 ၃။ အဆင့်အားလုံး ပြီးမှ တကယ် သိမ်းလိုက်မယ်
            user.save() # this is for when the form is valid
            return redirect('login') # this is for when the form is valid
        else:
            print(submit_form.errors) # this is for when the form is not valid
            return render(request, 'register.html', {'form': submit_form}) # this is for when the form is not valid , request is an object that contains all the information about the incoming HTTP request, 'register.html' is the template that will be rendered, {'form': submit_form} is the context that will be passed to the template
    context = {
        'form': form # 'from' is the key and form is the value, this is for when the form is not submitted
    }
    return render(request, 'register.html', context) # this syntax is work for both get and post method, request is an object that contains all the information about the incoming HTTP request, 'register.html' is the template that will be rendered, context is the context that will be passed to the template
 
# login
def login_view(request):
    if request.method == 'POST': 
        username = request.POST.get('username')
        password = request.POST.get('password')

        # use django authentication system to authenticate user
        # from django.contrib.auth import authenticate, login
        user = authenticate(request, username=username, password=password) # authenticate is a function that checks if the user exists in the database and if the password is correct
        if user:
            login(request, user)
            return redirect('/') # if the user is authenticated, redirect to home page
        else:
            alert_message = "Invalid username or password"
            return render(request, 'login.html', {'alert_message': alert_message}) # if the user is not authenticated, render the login page with an alert message
        

    return render(request, 'login.html') # if the request method is GET, render the login page


# logout
def logout(request):
    pass