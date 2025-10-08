from django.views.generic import ListView, DetailView, CreateView
from django.utils import timezone
from django.shortcuts import render
from datetime import timedelta
from .models import Dream
from .forms import DreamForm

class DreamListView(ListView):
    model = Dream
    template_name = 'dream_list.html'
    context_object_name = 'dreams'

    def get_queryset(self):
        qs = super().get_queryset().order_by('-created_at')
        category = self.request.GET.get('category')
        if category:
            qs = qs.filter(category=category)

        return qs


class DreamDetailView(DetailView):
    model = Dream
    template_name = 'dream_detail.html'
    context_object_name = 'dream'


class DreamCreateView(CreateView):
    model = Dream
    form_class = DreamForm
    template_name = 'dream_form.html'
    success_url = '/'

def soon_list(request):
    today = timezone.now().date()
    soon_date = today + timedelta(days=30)
    dreams = Dream.objects.filter(deadline__gte=today, deadline__lte=soon_date).order_by('deadline')
    return render(request, 'dream_list.html', {'dreams': dreams})