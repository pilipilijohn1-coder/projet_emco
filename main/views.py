from django.shortcuts import render, redirect
from django.shortcuts import (render, get_object_or_404)
from main.forms import ContactForm, RealisationForm, RealisationImageForm, ServiceForm
from main.models import Contact, Realisation, RealisationImage, Service
from django.core.mail import send_mail
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


# Create your views here.
def accueil(request):
    return render(request, 'acceuil.html')


def services(request):
    services = Service.objects.all()
    context = {'services':services}
    return render(request, 'services.html',context)

def realisations(request):
    return render(request, 'realisations.html')

def propos(request):
    return render(request, 'propos.html')

def service_detail(request,slug):
    service = get_object_or_404(Service, slug=slug)
    images = service.images.all()
    context = {
            'service':service,
            'images':images
        }
    return render(request, 'service_detail.html', context)

def realisations(request):

    realisations = Realisation.objects.prefetch_related(
        'services'
    ).all().order_by('-date_realisation')

    context = {
        'realisations': realisations
    }

    return render(
        request,
        'realisations.html',
        context
    )

def detail_realisation(
    request,
    slug
):

    realisation = get_object_or_404(
        Realisation.objects.prefetch_related(
            'services',
            'images'
        ),
        slug=slug
    )

    context = {
        'realisation': realisation
    }

    return render(
        request,
        'detail_realisation.html',
        context
    )

# =========================
#CONTACT
# =========================

def contact(request):

    form = ContactForm()

    if request.method == 'POST':

        form = ContactForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            contact = form.save()

            # =====================
            # EMAIL AU CLIENT
            # =====================

            send_mail(

                'Votre demande a été reçue - EMCo',

                f'''
Bonjour {contact.nom},

Nous avons bien reçu votre demande concernant :

Service : {contact.service}

Notre équipe vous contactera rapidement.

Merci de faire confiance à EMCo SARL.

Entreprise Moderne de Construction
''',

                None,

                [contact.email],

                fail_silently=True
            )

            # =====================
            # EMAIL A EMCo
            # =====================

            send_mail(

                'Nouveau message client',

                f'''
Nom : {contact.nom}

Email : {contact.email}

Téléphone : {contact.telephone}

Service : {contact.service}

Message :

{contact.message}
''',

                None,

                ['votreemail@gmail.com'],

                fail_silently=True
            )

            # =====================
            # MESSAGE SUCCES
            # =====================

            messages.success(

                request,

                "Votre demande a été envoyée avec succès."

            )

            return redirect(
                'contact'
            )

    context = {

        'form': form
    }

    return render(

        request,

        'contact.html',

        context
    )

@login_required(login_url='login')
def dashboard(request):

    total_services = Service.objects.count()

    total_realisations = Realisation.objects.count()

    total_contacts = Contact.objects.count()

    derniers_contacts = Contact.objects.order_by(
        '-date_creation'
    )[:5]

    context = {
        'total_services': total_services,
        'total_realisations': total_realisations,
        'total_contacts': total_contacts,
        'derniers_contacts': derniers_contacts,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )

@login_required
def services_dashboard(request):

    services = Service.objects.all()

    return render(
        request,
        'dashboard/service_list.html',
        {
            'services': services
        }
    )

@login_required
def ajouter_service(request):

    form = ServiceForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        form.save()

        return redirect(
            'services_dashboard'
        )

    return render(
        request,
        'dashboard/service_form.html',
        {
            'form': form
        }
    )

@login_required
def modifier_service(request, id):

    service = get_object_or_404(
        Service,
        id=id
    )

    form = ServiceForm(
        request.POST or None,
        request.FILES or None,
        instance=service
    )

    if form.is_valid():

        form.save()

        return redirect(
            'services_dashboard'
        )

    return render(
        request,
        'dashboard/service_form.html',
        {
            'form': form
        }
    )

@login_required
def supprimer_service(request, id):

    service = get_object_or_404(
        Service,
        id=id
    )

    service.delete()

    return redirect(
        'services_dashboard'
    )

@login_required
def realisations_dashboard(request):

    realisations = Realisation.objects.all()

    return render(
        request,
        'dashboard/realisation_list.html',
        {
            'realisations': realisations
        }
    )

@login_required
def ajouter_realisation(request):

    form = RealisationForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        form.save()

        return redirect(
            'realisations_dashboard'
        )

    return render(
        request,
        'dashboard/realisation_form.html',
        {
            'form': form
        }
    )

@login_required
def modifier_realisation(request, id):

    realisation = get_object_or_404(
        Realisation,
        id=id
    )

    form = RealisationForm(
        request.POST or None,
        request.FILES or None,
        instance=realisation
    )

    if form.is_valid():

        form.save()

        return redirect(
            'realisations_dashboard'
        )

    return render(
        request,
        'dashboard/realisation_form.html',
        {
            'form': form
        }
    )

@login_required
def supprimer_realisation(request, id):

    realisation = get_object_or_404(
        Realisation,
        id=id
    )

    realisation.delete()

    return redirect(
        'realisations_dashboard'
    )

@login_required
def galerie_realisation(request, id):

    realisation = get_object_or_404(
        Realisation,
        id=id
    )

    images = realisation.images.all()

    return render(
        request,
        'dashboard/galerie_realisation.html',
        {
            'realisation': realisation,
            'images': images
        }
    )

@login_required
def ajouter_image_realisation(request, id):

    realisation = get_object_or_404(
        Realisation,
        id=id
    )

    form = RealisationImageForm(
        request.POST or None,
        request.FILES or None
    )

    if form.is_valid():

        image = form.save(commit=False)

        image.realisation = realisation

        image.save()

        return redirect(
            'galerie_realisation',
            id=realisation.id
        )

    return render(
        request,
        'dashboard/image_realisation_form.html',
        {
            'form': form,
            'realisation': realisation
        }
    )

@login_required
def supprimer_image_realisation(request, id):

    image = get_object_or_404(
        RealisationImage,
        id=id
    )

    realisation_id = image.realisation.id

    image.delete()

    return redirect(
        'galerie_realisation',
        id=realisation_id
    )

@login_required
def messages_dashboard(request):

    messages = Contact.objects.order_by(
        '-date_creation'
    )

    selected_message = None

    message_id = request.GET.get('message')

    if message_id:

        selected_message = get_object_or_404(
            Contact,
            id=message_id
        )

        selected_message.lu = True
        selected_message.save()

    context = {

        'messages': messages,

        'selected_message': selected_message
    }

    return render(
        request,
        'dashboard/messages.html',
        context
    )

@login_required
def upload_realisation_images(request):

    form = RealisationImageForm()

    if request.method == 'POST':

        files = request.FILES.getlist('images')

        realisation_id = request.POST.get(
            'realisation'
        )

        titre = request.POST.get(
            'titre'
        )

        realisation = Realisation.objects.get(
            id=realisation_id
        )

        for file in files:

            RealisationImage.objects.create(

                realisation=realisation,

                image=file,

                titre=titre
            )

        messages.success(
            request,
            "Images ajoutées avec succès."
        )

        return redirect(
            'upload_realisation_images'
        )

    context = {
        'form': form
    }

    return render(
        request,
        'dashboard/upload_realisation.html',
        context
    )

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                "Nom ou mot de passe incorrect."
            )

    return render(
        request,
        'dashboard/login.html'
    )

def logout_view(request):

    logout(request)

    return redirect('login')

