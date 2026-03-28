from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import *
from .forms import *


def all_phones(request):
    phones = Phones.objects.all()
    return render(request, 'phones.html', context={'phones': phones})


def detail_phone(request, id):
    phone = get_object_or_404(Phones, id=id)
    return render(request, 'detail_phone.html', {'phone': phone})


def delete_phone(request, id):
    phone = get_object_or_404(Phones, id=id)
    if request.method == "POST":
        if phone:
            phone.delete()
            return redirect('main_phones')
    return render(request, 'delete_phone.html', context={'phone':phone})


class CreatePhone(View):
    def get(self, request):
        form = PhonesForm()
        return render(request, 'create_phone.html', context={'form': form})

    def post(self, request):
        form = PhonesForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('main_phones')
        return render(request, 'create_phone.html', context={'form': form})


class CreatePlatform(View):
    def get(self, request):
        form = PlatformForm()
        return render(request, 'create_platform.html', context={'form': form})

    def post(self, request):
        form = PlatformForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
        return render(request, 'create_platform.html', context={'form': form})


class UpdatePhone(View):
    def get(self, request, id):
        from django.shortcuts import get_object_or_404
        phone = get_object_or_404(Phones, id=id)
        form = PhonesForm(instance=phone)
        return render(request, 'update_phone.html', context={'form': form, 'phone': phone})

    def post(self, request, id):
        from django.shortcuts import get_object_or_404
        phone = get_object_or_404(Phones, id=id)
        form = PhonesForm(request.POST, request.FILES, instance=phone)
        if form.is_valid():
            form.save()
            return redirect('detail', phone.id)
        return render(request, 'update_phone.html', context={'form': form, 'phone': phone})
