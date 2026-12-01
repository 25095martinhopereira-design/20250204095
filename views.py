from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Education, Experience, Profile, Project, Skill


def _base():
    return {"profile": Profile.objects.first()}


def home(request):
    ctx = _base()
    ctx["featured"] = Project.objects.all()[:3]
    ctx["top_skills"] = Skill.objects.order_by("-proficiency")[:8]
    return render(request, "home.html", ctx)


def about(request):
    return render(request, "about.html", _base())


def education(request):
    ctx = _base()
    ctx["items"] = Education.objects.all()
    return render(request, "education.html", ctx)


def skills(request):
    ctx = _base()
    groups = {}
    for skill in Skill.objects.all():
        groups.setdefault(skill.get_skill_group_display(), []).append(skill)
    ctx["groups"] = groups
    return render(request, "skills.html", ctx)


def projects(request):
    ctx = _base()
    ctx["items"] = Project.objects.all()
    return render(request, "projects.html", ctx)


def experience(request):
    ctx = _base()
    ctx["items"] = Experience.objects.all()
    return render(request, "experience.html", ctx)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mensajen haruka ona. Obrigadu!")
            return redirect("contact")
        messages.error(request, "Favór hadi'a kampu ne'ebé marka ho mean.")
    else:
        form = ContactForm()
    ctx = _base()
    ctx["form"] = form
    return render(request, "contact.html", ctx)
