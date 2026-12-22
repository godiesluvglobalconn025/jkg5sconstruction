def company_info(request):
    """Shared company contact details and active services for layout templates."""
    from .models import Service

    return {
        'company': {
            'name': 'JKG5S Construction Company Ltd',
            'tagline': 'General Construction, Real Estate & Suppliers',
            'motto': 'We build it right, the first time.',
            'head_office': 'No. 13 Deeper Life Junction, Dogon Dutse, Jos, Plateau State, Nigeria',
            'branch_office': 'No. 92 BIC Plaza (Mustapha Katagum Plaza), Ahmadu Bello Way, Bauchi, Bauchi State, Nigeria',
            'phone_primary': '08050939972',
            'phone_secondary': '08030761782',
            'whatsapp_primary_url': 'https://wa.me/2348050939972',
            'whatsapp_secondary_url': 'https://wa.me/2348030761782',
            'email': 'jkg5sconstruction@gmail.com',
        },
        'nav_services': Service.objects.filter(is_active=True),
    }
