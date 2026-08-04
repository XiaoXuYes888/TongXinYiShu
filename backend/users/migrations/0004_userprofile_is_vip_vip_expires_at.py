from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0003_alter_feedback_content_alter_feedback_created_at_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='userprofile',
            name='is_vip',
            field=models.BooleanField(default=False, verbose_name='VIP会员'),
        ),
        migrations.AddField(
            model_name='userprofile',
            name='vip_expires_at',
            field=models.DateTimeField(blank=True, null=True, verbose_name='VIP到期时间'),
        ),
    ]
