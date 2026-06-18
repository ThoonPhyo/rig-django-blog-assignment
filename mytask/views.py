from django.shortcuts import render, redirect #redirect is for go directly
from django.http import HttpResponse
from .models import * # * for all 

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
        
