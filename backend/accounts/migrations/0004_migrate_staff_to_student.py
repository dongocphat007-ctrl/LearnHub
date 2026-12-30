from django.db import migrations


def migrate_staff_to_student(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    StudentProfile = apps.get_model("accounts", "StudentProfile")
    User.objects.filter(role="staff").update(role="student")
    for user in User.objects.filter(role="student"):
        StudentProfile.objects.get_or_create(user=user)


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0003_department_position_user_avatar_user_google_sub_and_more"),
    ]

    operations = [
        migrations.RunPython(migrate_staff_to_student, migrations.RunPython.noop),
    ]
