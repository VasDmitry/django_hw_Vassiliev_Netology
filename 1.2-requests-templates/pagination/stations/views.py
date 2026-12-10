import csv

from django.shortcuts import render, redirect
from django.urls import reverse

from django.conf import settings
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

with open(settings.BUS_STATION_CSV, "r", encoding="utf-8") as file:
    stations_list = []
    rows = csv.DictReader(file)
    for row in rows:
        stations_list.append(row)


def index(request):
    return redirect(reverse("bus_stations"))


def bus_stations(request):
    paginator = Paginator(stations_list, 10)
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице

    context = {
        "bus_stations": page_obj,
        "page": page_obj,
    }
    return render(request, "stations/index.html", context)
