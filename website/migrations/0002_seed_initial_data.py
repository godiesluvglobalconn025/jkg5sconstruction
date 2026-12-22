from django.db import migrations

INITIAL_SERVICES = [
    {
        'number_label': '01',
        'name': 'Building Construction',
        'slug': 'building-construction',
        'short_description': (
            'Construction of residential houses, duplexes, flats, offices, schools, hospitals, '
            'churches, mosques, and shopping complexes from foundation to finishing.'
        ),
        'image_path': 'images/service-building.jpg',
        'display_order': 1,
        'is_active': True,
    },
    {
        'number_label': '02',
        'name': 'Renovation and Remodelling',
        'slug': 'renovation-and-remodelling',
        'short_description': (
            'Renovation, expansion, and remodelling of old buildings, offices, and homes '
            'to give them a new, structural, and modern look.'
        ),
        'image_path': 'images/service-renovation.jpg',
        'display_order': 2,
        'is_active': True,
    },
    {
        'number_label': '03',
        'name': 'Road and Civil Works',
        'slug': 'road-and-civil-works',
        'short_description': (
            'Construction of roads, drainages, culverts, interlocking, fencing, and other '
            'civil engineering works engineered for durability.'
        ),
        'image_path': 'images/service-civil.jpg',
        'display_order': 3,
        'is_active': True,
    },
    {
        'number_label': '04',
        'name': 'Architectural and Building Plans',
        'slug': 'architectural-and-building-plans',
        'short_description': (
            'We assist clients with building plans, site supervision, and professional '
            'guidance on approvals and building standards.'
        ),
        'image_path': 'images/service-architecture.jpg',
        'display_order': 4,
        'is_active': True,
    },
    {
        'number_label': '05',
        'name': 'Borehole and Water Works',
        'slug': 'borehole-and-water-works',
        'short_description': (
            'Borehole drilling, overhead tanks, and reliable water reticulation systems '
            'for residential homes and organizations.'
        ),
        'image_path': 'images/service-borehole.jpg',
        'display_order': 5,
        'is_active': True,
    },
    {
        'number_label': '06',
        'name': 'General Supply and Construction Materials',
        'slug': 'general-supply-and-construction-materials',
        'short_description': (
            'Reliable supply of quality building materials, including cement, blocks, sand, '
            'gravel, steel, and finishing materials.'
        ),
        'image_path': 'images/service-materials.jpg',
        'display_order': 6,
        'is_active': True,
    },
    {
        'number_label': '07',
        'name': 'Real Estate Development & Property Services',
        'slug': 'real-estate',
        'short_description': (
            'Development and sales of residential housing estates, commercial plazas, '
            'verified land acquisition, leasing, and end-to-end property management.'
        ),
        'image_path': 'images/service-realestate.jpg',
        'display_order': 7,
        'is_active': True,
    },
]

INITIAL_REAL_ESTATE_OFFERINGS = [
    {
        'title': 'Residential Housing Estates & Homes',
        'category': 'Residential Real Estate',
        'description': (
            'Well-planned duplexes, bungalows, and family flats built with durable structural '
            'engineering, secure perimeter fencing, and modern estate infrastructure.'
        ),
        'location_scope': 'Bauchi, Jos & Across Nigeria',
        'display_order': 1,
        'is_active': True,
    },
    {
        'title': 'Commercial Plazas & Office Spaces',
        'category': 'Commercial Real Estate',
        'description': (
            'Strategic shopping complexes, corporate office blocks, and mixed-use commercial '
            'buildings designed for high accessibility and lasting rental value.'
        ),
        'location_scope': 'Bauchi & Plateau States',
        'display_order': 2,
        'is_active': True,
    },
    {
        'title': 'Verified Land Acquisition & Site Prep',
        'category': 'Land & Development',
        'description': (
            'Guidance on verified plots, survey alignment, clearing, drainage, culverts, and '
            'turnkey estate site preparation before construction begins.'
        ),
        'location_scope': 'Bauchi, Jos & Northern Nigeria',
        'display_order': 3,
        'is_active': True,
    },
    {
        'title': 'Property Management, Leasing & Advisory',
        'category': 'Property Management',
        'description': (
            'Ongoing building maintenance, renovation upgrades, facility supervision, and '
            'honest investment advisory to protect long-term asset value.'
        ),
        'location_scope': 'Nationwide Advisory',
        'display_order': 4,
        'is_active': True,
    },
]


def seed_initial_data(apps, schema_editor):
    Service = apps.get_model('website', 'Service')
    RealEstateOffering = apps.get_model('website', 'RealEstateOffering')

    for item in INITIAL_SERVICES:
        Service.objects.update_or_create(slug=item['slug'], defaults=item)

    for item in INITIAL_REAL_ESTATE_OFFERINGS:
        RealEstateOffering.objects.update_or_create(title=item['title'], defaults=item)


def reverse_seed(apps, schema_editor):
    Service = apps.get_model('website', 'Service')
    RealEstateOffering = apps.get_model('website', 'RealEstateOffering')
    Service.objects.filter(slug__in=[s['slug'] for s in INITIAL_SERVICES]).delete()
    RealEstateOffering.objects.filter(
        title__in=[r['title'] for r in INITIAL_REAL_ESTATE_OFFERINGS]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('website', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_initial_data, reverse_seed),
    ]
