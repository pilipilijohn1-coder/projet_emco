from django.db import models

# Create your models here.
class Service(models.Model):
    nom = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    image_principale = models.ImageField(upload_to='services/')
    def __str__(self):
        return self.nom
    
class ServiceImage(models.Model):
    service = models.ForeignKey(
            Service,
            on_delete= models.CASCADE,
            related_name='images'
        )
    image = models.ImageField(upload_to='services/gallery')
    titre = models.CharField(max_length=200,blank=True)
    importance = models.PositiveIntegerField(default=0)
    def __str__(self):
        return f"image de {self.service.nom}"

# =========================
# REALISATIONS / CHANTIERS
# =========================
class Realisation(models.Model):

    titre = models.CharField(
        max_length=200
    )

    slug = models.SlugField(
        unique=True
    )

    description = models.TextField()

    lieu = models.CharField(
        max_length=200
    )

    date_realisation = models.DateField()

    image_principale = models.ImageField(
        upload_to='realisations/'
    )

    services = models.ManyToManyField(
        Service,
        related_name='realisations'
    )

    def __str__(self):
        return self.titre

# =========================
# IMAGES DES REALISATIONS
# =========================
class RealisationImage(models.Model):

    realisation = models.ForeignKey(
        Realisation,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='realisations/gallery/'
    )

    titre = models.CharField(
        max_length=200,
        blank=True
    )

    def __str__(self):
        return self.realisation.titre

class Contact(models.Model):

    nom = models.CharField(max_length=100)

    email = models.EmailField()

    telephone = models.CharField(
        max_length=30
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    message = models.TextField()

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.nom

class Contact(models.Model):

    SERVICE_CHOICES = [
        ('Cloisonnement', 'Cloisonnement'),
        ('Acoustique', 'Plafond acoustique'),
        ('Gyproc', 'Plafond Gyproc'),
        ('Revêtement', 'Revêtement mural'),
        ('Portes', 'Portes'),
        ('Charpente', 'Charpente aluminium'),
    ]

    nom = models.CharField(max_length=100)

    email = models.EmailField()

    telephone = models.CharField(max_length=30)

    service = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES
    )

    message = models.TextField()

    image = models.ImageField(
        upload_to='contacts/',
        blank=True,
        null=True
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )
    lu = models.BooleanField(default=False)

    def __str__(self):
        return self.nom



