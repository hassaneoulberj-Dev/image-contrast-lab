"""Test de fumée de l'interface avec Streamlit AppTest (sans navigateur)."""
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / 'Application.py')


class AppSmokeTests(unittest.TestCase):
    def test_demo_runs_without_error(self):
        app = AppTest.from_file(APP, default_timeout=60).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.title[0].value, 'Image Contrast Lab')

    def test_manual_settings(self):
        app = AppTest.from_file(APP, default_timeout=60).run()
        app.sidebar.checkbox[0].uncheck().run()
        app.sidebar.slider[2].set_value(1.5).run()
        self.assertFalse(app.exception)


if __name__ == '__main__':
    unittest.main()
