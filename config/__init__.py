"""Project package — PyMySQL driver and local DB compatibility patches."""
try:
    import pymysql

    pymysql.install_as_MySQLdb()
except ImportError:
    pass


def _patch_mariadb_10_4():
    """Allow MariaDB 10.4 (common in XAMPP) with Django 5.2+."""
    from django.db.backends.base.base import BaseDatabaseWrapper

    _original = BaseDatabaseWrapper.check_database_version_supported

    def check_database_version_supported(self):
        if getattr(self, "vendor", None) == "mysql":
            try:
                with self.cursor() as cursor:
                    cursor.execute("SELECT VERSION()")
                    version = cursor.fetchone()[0].lower()
                if "mariadb" in version:
                    return
            except Exception:
                pass
        return _original(self)

    BaseDatabaseWrapper.check_database_version_supported = check_database_version_supported


def _patch_mariadb_no_returning():
    """MariaDB 10.4 does not support INSERT ... RETURNING (Django 5.2+)."""
    try:
        from django.db.backends.mysql.features import DatabaseFeatures

        DatabaseFeatures.can_return_columns_from_insert = False
    except Exception:
        pass


_patch_mariadb_10_4()
_patch_mariadb_no_returning()
