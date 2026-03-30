from django.shortcuts import get_object_or_404, redirect, render

from .forms import CreatePlayerForm
from .models import VoleyPlayerLlist


def index(request):
    players = VoleyPlayerLlist.objects.order_by("-id")[:5]
    total_players = VoleyPlayerLlist.objects.count()
    return render(
        request,
        "index.html",
        {"players": players, "total_players": total_players},
    )


def player_list(request):
    players = VoleyPlayerLlist.objects.all()
    return render(request, "player_list.html", {"players": players})


def add_player(request):
    if request.method == "POST":
        form = CreatePlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("player_list")
    else:
        form = CreatePlayerForm()
    return render(
        request,
        "player_form.html",
        {"form": form, "page_title": "Add Player", "button_text": "Save Player"},
    )


def player_detail(request, player_id):
    player = get_object_or_404(VoleyPlayerLlist, id=player_id)
    return render(request, "player_detail.html", {"player": player})


def update_player(request, player_id):
    player = get_object_or_404(VoleyPlayerLlist, id=player_id)
    if request.method == "POST":
        form = CreatePlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect("player_list")
    else:
        form = CreatePlayerForm(instance=player)
    return render(
        request,
        "player_form.html",
        {"form": form, "page_title": "Update Player", "button_text": "Update Player"},
    )


def delete_player(request, player_id):
    player = get_object_or_404(VoleyPlayerLlist, id=player_id)
    if request.method == "POST":
        player.delete()
        return redirect("player_list")
    return render(request, "delete_player.html", {"player": player})
