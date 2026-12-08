from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ConsultationRequestForm
from .models import ConsultationRequest


def consultation(request):
    if request.method == "POST":
        form = ConsultationRequestForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data["client_phone"]
            already_waiting = ConsultationRequest.objects.filter(
                client_phone=phone, status="new"
            ).exists()
            if not already_waiting:
                form.save()
            messages.success(request, "Заявка отправлена! Мы вам перезвоним.")
        else:
            messages.error(request, "Не удалось отправить заявку. Проверьте номер телефона.")
        return redirect(f"{reverse('index')}#consultation")

    form = ConsultationRequestForm()
    return render(request, "consultation.html", {"form": form})
