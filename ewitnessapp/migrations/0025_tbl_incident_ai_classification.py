from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("ewitnessapp", "0024_alter_tbl_feedback_user_id"),
    ]

    operations = [
        migrations.AddField(
            model_name="tbl_incident",
            name="description",
            field=models.TextField(default=""),
        ),
        migrations.AddField(
            model_name="tbl_incident",
            name="ai_category",
            field=models.CharField(default="", max_length=100),
        ),
        migrations.AddField(
            model_name="tbl_incident",
            name="ai_confidence",
            field=models.FloatField(default=0.0),
        ),
    ]
