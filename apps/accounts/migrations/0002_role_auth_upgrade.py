import django.db.models.deletion
import django.utils.timezone
from django.db import migrations, models


def migrate_roles(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    mapping = {
        "admin": "super_admin",
        "operator": "traffic_officer",
        "analyst": "analytics_officer",
        "viewer": "incident_officer",
    }
    for user in User.objects.all():
        if user.role in mapping:
            user.role = mapping[user.role]
        if not user.full_name:
            user.full_name = user.username
        user.save(update_fields=["role", "full_name"])


class Migration(migrations.Migration):

    dependencies = [
        ("cities", "0001_initial"),
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="user",
            name="city",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="users",
                to="cities.city",
            ),
        ),
        migrations.AddField(
            model_name="user",
            name="created_at",
            field=models.DateTimeField(
                auto_now_add=True,
                default=django.utils.timezone.now,
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="user",
            name="full_name",
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AddField(
            model_name="user",
            name="profile_image",
            field=models.ImageField(blank=True, null=True, upload_to="profiles/"),
        ),
        migrations.AlterField(
            model_name="user",
            name="email",
            field=models.EmailField(max_length=254, unique=True),
        ),
        migrations.AlterField(
            model_name="user",
            name="role",
            field=models.CharField(
                choices=[
                    ("super_admin", "Super Admin"),
                    ("city_admin", "City Admin"),
                    ("traffic_officer", "Traffic Officer"),
                    ("emergency_officer", "Emergency Officer"),
                    ("incident_officer", "Incident Officer"),
                    ("analytics_officer", "Analytics Officer"),
                ],
                default="traffic_officer",
                max_length=30,
            ),
        ),
        migrations.RemoveField(model_name="user", name="department"),
        migrations.RemoveField(model_name="user", name="phone"),
        migrations.RunPython(migrate_roles, migrations.RunPython.noop),
    ]
