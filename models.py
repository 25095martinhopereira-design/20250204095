from django.db import models


class Profile(models.Model):
    fullname = models.CharField("Naran kompletu", max_length=150)
    photo = models.ImageField("Fotografia perfil", upload_to="profile/", blank=True, null=True)
    profession = models.CharField("Títulu / profisaun", max_length=150)
    tagline = models.CharField("Introdusaun badak", max_length=300)
    biography = models.TextField("Biografia", blank=True)
    about_me = models.TextField("Deskrisaun kona-ba an rasik", blank=True)
    date_of_birth = models.DateField("Data moris (opsionál)", blank=True, null=True)
    hometown = models.CharField("Fatin moris", max_length=150, blank=True)
    email = models.EmailField("Email")
    phone = models.CharField("Telefone", max_length=30, blank=True)
    cv_file = models.FileField("Ficheiru CV (opsionál)", upload_to="cv/", blank=True, null=True)
    github_link = models.URLField("GitHub", blank=True)
    facebook_link = models.URLField("Facebook", blank=True)
    instagram_link = models.URLField("Instagram", blank=True)

    class Meta:
        db_table = "profile"
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.fullname

    @property
    def first_name(self):
        return self.fullname.split()[0] if self.fullname else ""


class Education(models.Model):
    DEGREE_CHOICES = [
        ("SMA", "Ensinu Sekundáriu (SMA/SMK)"),
        ("D3", "Diploma 3 (D3)"),
        ("S1", "Lisensiatura / Bacharel (S1)"),
        ("S2", "Mestrado (S2)"),
        ("S3", "Doutoramentu (S3)"),
        ("COURSE", "Kursu / Sertifikasaun"),
    ]
    school = models.CharField("Naran instituisaun", max_length=200)
    degree = models.CharField("Nivel edukasaun", max_length=20, choices=DEGREE_CHOICES)
    major = models.CharField("Área estudu", max_length=150, blank=True)
    year_from = models.PositiveSmallIntegerField("Tinan hahú")
    year_to = models.PositiveSmallIntegerField("Tinan remata", blank=True, null=True)
    notes = models.TextField("Nota", blank=True)

    class Meta:
        db_table = "education"
        verbose_name = "Education"
        verbose_name_plural = "Education"
        ordering = ["-year_from"]

    def __str__(self):
        return f"{self.school} ({self.degree})"


class Skill(models.Model):
    GROUP_CHOICES = [
        ("BACKEND", "Backend"),
        ("FRONTEND", "Frontend"),
        ("DATABASE", "Database"),
        ("OTHER", "Seluk"),
    ]
    skill_name = models.CharField("Naran abilidade", max_length=100)
    skill_group = models.CharField("Grupu", max_length=20, choices=GROUP_CHOICES, default="OTHER")
    proficiency = models.PositiveSmallIntegerField("Nivel (0-100)", default=50)
    icon_class = models.CharField("Icon Bootstrap (ex: bi bi-database)", max_length=60, blank=True)
    sort_no = models.PositiveSmallIntegerField("Orden", default=0)

    class Meta:
        db_table = "skill"
        verbose_name = "Skill"
        verbose_name_plural = "Skills"
        ordering = ["skill_group", "sort_no", "skill_name"]

    def __str__(self):
        return f"{self.skill_name} ({self.proficiency}%)"


class Project(models.Model):
    title = models.CharField("Naran projetu", max_length=200)
    summary = models.TextField("Deskrisaun projetu")
    cover = models.ImageField("Fotografia projetu", upload_to="projects/", blank=True, null=True)
    tech_stack = models.CharField("Teknolojia ne'ebé uza", max_length=250,
                                  help_text="Separa ho vírgula: Python, Django, MySQL")
    demo_url = models.URLField("Link projetu", blank=True)
    repo_url = models.URLField("Link GitHub", blank=True)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "project"
        verbose_name = "Project"
        verbose_name_plural = "Projects"
        ordering = ["-created"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]


class Experience(models.Model):
    organization = models.CharField("Naran instituisaun / empresa", max_length=200)
    role = models.CharField("Kargu servisu", max_length=150)
    date_from = models.DateField("Data hahú")
    date_to = models.DateField("Data remata (husik mamuk = agora)", blank=True, null=True)
    details = models.TextField("Deskrisaun esperiénsia", blank=True)

    class Meta:
        db_table = "experience"
        verbose_name = "Experience"
        verbose_name_plural = "Experience"
        ordering = ["-date_from"]

    def __str__(self):
        return f"{self.role} - {self.organization}"


class ContactMessage(models.Model):
    sender_name = models.CharField("Naran visitante", max_length=120)
    sender_email = models.EmailField("Email visitante")
    subject = models.CharField("Assuntu", max_length=200)
    body = models.TextField("Mensajen")
    seen = models.BooleanField("Lee ona", default=False)
    received_at = models.DateTimeField("Data simu", auto_now_add=True)

    class Meta:
        db_table = "contact_message"
        verbose_name = "Contact message"
        verbose_name_plural = "Contact messages"
        ordering = ["-received_at"]

    def __str__(self):
        return f"{self.sender_name}: {self.subject}"
