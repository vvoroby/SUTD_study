from django.shortcuts import redirect, render

from .forms import ReviewForm
from .models import Review


def review_list(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("review_list")
    else:
        form = ReviewForm()

    reviews = Review.objects.filter(is_verified=True)
    return render(
        request,
        "reviews/review_list.html",
        {"reviews": reviews, "form": form},
    )
