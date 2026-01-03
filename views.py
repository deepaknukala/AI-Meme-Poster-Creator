from django.shortcuts import render
from .forms import MemeForm
from .meme_generator import generate_meme


def home(request):
    meme_img = None

    if request.method == "POST":
        form = MemeForm(request.POST, request.FILES)
        if form.is_valid():
            meme = form.save()              # Save image & text
            generate_meme(
                meme.image.path,
                meme.top_text,
                meme.bottom_text
            )
            meme_img = meme.image.url       # Show generated image
    else:
        form = MemeForm()

    return render(request, "home.html", {"form": form, "meme_img": meme_img})
