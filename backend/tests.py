from tempfile import TemporaryDirectory

from django.core.management import call_command
from django.templatetags.static import static
from django.test import SimpleTestCase
from django.urls import reverse


class AdminStaticFilesTests(SimpleTestCase):
    def test_login_serves_collected_stylesheet_with_debug_off(self):
        with TemporaryDirectory() as root, self.settings(DEBUG=False, STATIC_ROOT=root):
            call_command("collectstatic", interactive=False, verbosity=0)
            stylesheet = static("admin/css/base.css")
            self.assertContains(self.client.get(reverse("admin:login")), f'href="{stylesheet}"')
            response = self.client.get(stylesheet)
            self.addCleanup(response.close)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.headers["Content-Type"].split(";")[0], "text/css")
            self.assertGreater(int(response.headers["Content-Length"]), 0)
