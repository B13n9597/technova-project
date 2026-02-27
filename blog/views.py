from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Post, Comment, Contact,Category


def home(request):
    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {'posts': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and message:  
            Comment.objects.create(
                post=post,
                name=name,
                email=email,   
                message=message
            )
            return redirect('post_detail_url', id=id)

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments
    })


def about(request):
    return render(request, 'about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            Contact.objects.create(
                name=name,
                email=email,
                message=message
            )
           
    return render(request, 'contact.html')



def category_list(request):
    categories = Category.objects.all()
    
    if request.method == 'POST':
       
        name = request.POST.get('name')  
        
        if name:  
            obj = Category()
            obj.name = name
            obj.save()
            
    return render(request, 'category.html', {'categories': categories})



def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    return render(request, 'category_detail.html', {'category': category})


def update_category(request, id):
    category = get_object_or_404(Category, id=id)
    
    if request.method == 'POST':
       
        category.name = request.POST.get('name')
        category.description = request.POST.get('description', '')
        category.save()
        return redirect('category_list_url')
    
    
    return render(request, 'update_category.html', {'category': category})


def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    
    if request.method == 'POST':
        category.delete()
        return redirect('category_list_url')
    
    return render(request, 'delete_category.html', {'category': category})