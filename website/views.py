from urllib.parse import quote
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie
from .forms import ContactInquiryForm
from .models import ContactInquiry, RealEstateOffering, Service


def home(request):
    """Landing page showcasing construction services, real estate, and company trust pillars."""
    services = Service.objects.filter(is_active=True)
    real_estate_offerings = RealEstateOffering.objects.filter(is_active=True)
    return render(request, 'website/home.html', {
        'services': services,
        'real_estate_offerings': real_estate_offerings,
        'active_page': 'home',
    })


def about(request):
    """About Us page with company story, vision, mission, core values, and approach."""
    return render(request, 'website/about.html', {
        'active_page': 'about',
    })


@never_cache
@ensure_csrf_cookie
def contact(request):
    """Minimalistic Contact Us page with itemized service dropdown and DB storage."""
    services = Service.objects.filter(is_active=True)
    submitted_inquiry = None
    whatsapp_share_url = ''
    email_share_url = ''

    submitted_ref = request.GET.get('submitted')
    if submitted_ref:
        submitted_inquiry = ContactInquiry.objects.prefetch_related('services').filter(
            reference_code=submitted_ref
        ).first()

    if request.method == 'POST':
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save()
            return redirect(f"{request.path}?submitted={inquiry.reference_code}#quote")
    else:
        initial = {}
        requested_service = request.GET.get('service', '').strip()
        if requested_service:
            matched = services.filter(slug__iexact=requested_service).first()
            if not matched:
                matched = services.filter(name__iexact=requested_service).first()
            if matched:
                initial['service'] = matched.pk
        form = ContactInquiryForm(initial=initial)

    if submitted_inquiry:
        selected_names = ', '.join(s.name for s in submitted_inquiry.services.all())
        summary_lines = [
            f'Hello JKG5S Construction Company Ltd (Ref: {submitted_inquiry.reference_code}),',
            'I just submitted a project inquiry on your website:',
            '',
            f'Name: {submitted_inquiry.full_name}',
            f'Phone/WhatsApp: {submitted_inquiry.phone}',
            f'Email: {submitted_inquiry.email}' if submitted_inquiry.email else None,
            f'Location: {submitted_inquiry.project_location}',
            f'Preferred Contact: {submitted_inquiry.get_preferred_contact_display()}',
            f'Service: {selected_names}',
            f'Message: {submitted_inquiry.message}',
        ]
        summary_text = '\n'.join(line for line in summary_lines if line is not None)
        whatsapp_share_url = f'https://wa.me/2348050939972?text={quote(summary_text)}'
        subject = f'Inquiry {submitted_inquiry.reference_code} - {submitted_inquiry.project_location}'
        email_share_url = (
            f'mailto:jkg5sconstruction@gmail.com?subject={quote(subject)}'
            f'&body={quote(summary_text)}'
        )

    return render(request, 'website/contact.html', {
        'active_page': 'contact',
        'form': form,
        'submitted_inquiry': submitted_inquiry,
        'whatsapp_share_url': whatsapp_share_url,
        'email_share_url': email_share_url,
    })
