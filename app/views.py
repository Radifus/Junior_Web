from django.views.generic import TemplateView
from app.models import Mentors, Course, Projects


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['courses'] = Course.objects.all()
        context['mentors'] = Mentors.objects.all()
        context['projects'] = Projects.objects.all()

        return context