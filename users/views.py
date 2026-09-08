from django.shortcuts import get_object_or_404, render
from django.contrib.auth import get_user_model
from reviews.models import Review  


def author_profile_view(request, username):
    User = get_user_model()
    author = get_object_or_404(User, username=username)
    reviews = Review.objects.filter(author=author).order_by('-created_at')
    context = {
        'author': author,
        'reviews': reviews,
    }
    return render(request, 'users/author_profile.html', context)
