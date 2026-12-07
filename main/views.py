from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .forms import FoodForm
from .models import Food, Consume

MAX_FOODS_PER_VISITOR = 100


def get_key(request):
    """Return this visitor's private session key (creating the session if needed)."""
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def visible_foods(key):
    """Shared foods (added by an admin) plus the foods this visitor created."""
    return Food.objects.filter(Q(session_key="") | Q(session_key=key)).order_by("name")


def render_index(request, key, food_form=None, status=200):
    # Only this visitor's entries, and only today's (so totals are daily).
    consumed_foods = (
        Consume.objects
        .filter(session_key=key, date=timezone.localdate())
        .select_related("food_consume")
    )
    context = {
        "foods": visible_foods(key),
        "consumed_foods": consumed_foods,
        "my_foods": Food.objects.filter(session_key=key).order_by("name"),
        "food_form": food_form or FoodForm(),
        "max_foods": MAX_FOODS_PER_VISITOR,
    }
    return render(request, "main/index.html", context, status=status)


def index(request):
    key = get_key(request)

    if request.method == "POST":
        food_id = request.POST.get("food", "")
        if food_id.isdigit():
            # Only shared foods or this visitor's own foods can be logged.
            food = get_object_or_404(visible_foods(key), id=int(food_id))
            Consume.objects.create(session_key=key, food_consume=food)
        return redirect("main:index")

    return render_index(request, key)


def add_food(request):
    key = get_key(request)
    if request.method != "POST":
        return redirect("main:index")

    form = FoodForm(request.POST)
    if Food.objects.filter(session_key=key).count() >= MAX_FOODS_PER_VISITOR:
        form.add_error(None, f"You can create up to {MAX_FOODS_PER_VISITOR} foods. Delete one first.")
    elif form.is_valid():
        food = form.save(commit=False)
        food.session_key = key
        food.save()
        return redirect("main:index")
    return render_index(request, key, food_form=form, status=400)


def delete_food(request, id):
    # Visitors can only delete foods they created (shared foods have an empty key).
    food = get_object_or_404(Food, id=id, session_key=get_key(request))
    if request.method == "POST":
        food.delete()
    return redirect("main:index")


def delete_consume(request, id):
    # 404 unless the entry belongs to this visitor's session.
    consumed_food = get_object_or_404(Consume, id=id, session_key=get_key(request))
    if request.method == "POST":
        consumed_food.delete()
        return redirect("main:index")
    return render(request, "main/delete.html")