"""Модели предметной области службы поддержки (схема БД без миграций Django)."""
from django.db import models


class Roles(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'roles'

    def __str__(self) -> str:
        return self.name


class Users(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password_hash = models.CharField(max_length=255)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(max_length=150, unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.ForeignKey(Roles, models.DO_NOTHING)
    is_active = models.BooleanField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'users'

    def __str__(self) -> str:
        return self.username


class Clients(models.Model):
    company_name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=200)
    email = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True, null=True)
    inn = models.CharField(max_length=20, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'clients'

    def __str__(self) -> str:
        return self.company_name


class Services(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    is_active = models.BooleanField()
    created_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'services'

    def __str__(self) -> str:
        return self.name


class RequestStatuses(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'request_statuses'

    def __str__(self) -> str:
        return self.name


class Priorities(models.Model):
    name = models.CharField(max_length=50, unique=True)
    level_value = models.IntegerField(unique=True)

    class Meta:
        managed = True
        db_table = 'priorities'

    def __str__(self) -> str:
        return self.name


class Requests(models.Model):
    client = models.ForeignKey(Clients, models.DO_NOTHING)
    service = models.ForeignKey(Services, models.DO_NOTHING)
    status = models.ForeignKey(RequestStatuses, models.DO_NOTHING)
    priority = models.ForeignKey(Priorities, models.DO_NOTHING)
    created_by_user = models.ForeignKey(Users, models.DO_NOTHING)
    assigned_to_user = models.ForeignKey(
        Users,
        models.DO_NOTHING,
        related_name='requests_assigned_to_user_set',
        blank=True,
        null=True,
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    desired_deadline = models.DateField(blank=True, null=True)
    actual_deadline = models.DateField(blank=True, null=True)
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    final_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    closed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'requests'

    def __str__(self) -> str:
        return self.title


class RequestComments(models.Model):
    request = models.ForeignKey(Requests, models.DO_NOTHING)
    user = models.ForeignKey(Users, models.DO_NOTHING)
    comment_text = models.TextField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'request_comments'


class RequestHistory(models.Model):
    request = models.ForeignKey(Requests, models.DO_NOTHING)
    changed_by_user = models.ForeignKey(Users, models.DO_NOTHING)
    field_name = models.CharField(max_length=100)
    old_value = models.TextField(blank=True, null=True)
    new_value = models.TextField(blank=True, null=True)
    changed_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'request_history'


class Attachments(models.Model):
    request = models.ForeignKey(Requests, models.DO_NOTHING)
    uploaded_by_user = models.ForeignKey(Users, models.DO_NOTHING)
    file_name = models.CharField(max_length=255)
    file_path = models.TextField()
    uploaded_at = models.DateTimeField()

    class Meta:
        managed = True
        db_table = 'attachments'
