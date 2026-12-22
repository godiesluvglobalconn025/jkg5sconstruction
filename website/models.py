from django.db import models


class Service(models.Model):
    """Construction, supply, or real estate service offered by JKG5S."""

    number_label = models.CharField(max_length=4, help_text='Display badge such as 01, 02...')
    name = models.CharField(max_length=140)
    slug = models.SlugField(max_length=140, unique=True)
    short_description = models.TextField()
    image_path = models.CharField(
        max_length=255,
        default='images/service-building.jpg',
        help_text='Path relative to static/ (e.g. images/service-building.jpg).',
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'id']

    def __str__(self):
        return f'{self.number_label}. {self.name}'


class RealEstateOffering(models.Model):
    """Real estate services and property solutions showcased on the landing page."""

    title = models.CharField(max_length=140)
    category = models.CharField(max_length=80)
    description = models.TextField()
    location_scope = models.CharField(max_length=120, default='Bauchi, Jos & Across Nigeria')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Real Estate Offering'
        verbose_name_plural = 'Real Estate Offerings'

    def __str__(self):
        return self.title


class ContactInquiry(models.Model):
    """Client inquiry / free site visit & quotation request stored in the database."""

    CONTACT_WHATSAPP = 'whatsapp'
    CONTACT_PHONE = 'phone'
    CONTACT_EMAIL = 'email'
    CONTACT_METHOD_CHOICES = [
        (CONTACT_WHATSAPP, 'WhatsApp'),
        (CONTACT_PHONE, 'Phone Call'),
        (CONTACT_EMAIL, 'Email'),
    ]

    STATUS_NEW = 'new'
    STATUS_REVIEWED = 'reviewed'
    STATUS_VISIT_SCHEDULED = 'site_visit_scheduled'
    STATUS_QUOTED = 'quoted'
    STATUS_CLOSED = 'closed'
    STATUS_CHOICES = [
        (STATUS_NEW, 'New Inquiry'),
        (STATUS_REVIEWED, 'Under Review'),
        (STATUS_VISIT_SCHEDULED, 'Site Visit Scheduled'),
        (STATUS_QUOTED, 'Quotation Sent'),
        (STATUS_CLOSED, 'Closed'),
    ]

    reference_code = models.CharField(max_length=24, unique=True, blank=True)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=40)
    email = models.EmailField(blank=True)
    project_location = models.CharField(max_length=150)
    services = models.ManyToManyField(
        Service,
        related_name='inquiries',
        help_text='Itemized services selected by the client.',
    )
    preferred_contact = models.CharField(
        max_length=20,
        choices=CONTACT_METHOD_CHOICES,
        default=CONTACT_WHATSAPP,
    )
    message = models.TextField()
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=STATUS_NEW)
    staff_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Inquiry'
        verbose_name_plural = 'Contact Inquiries'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if not self.reference_code:
            self.reference_code = f'JKG-{self.pk:04d}'
            super().save(update_fields=['reference_code'])

    def __str__(self):
        code = self.reference_code or f'#{self.pk}'
        return f'{code} — {self.full_name} ({self.project_location})'
