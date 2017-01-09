# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import migrations


DROP_TABLES = """\
    DROP TABLE IF EXISTS social_auth_association CASCADE;
    DROP TABLE IF EXISTS social_auth_code CASCADE;
    DROP TABLE IF EXISTS social_auth_nonce CASCADE;
    DROP TABLE IF EXISTS social_auth_usersocialauth CASCADE;
"""


class Migration(migrations.Migration):

    dependencies = [
        ('status', '0007_migration_irc_nick'),
    ]

    operations = [
        migrations.RunSQL(DROP_TABLES)
    ]
