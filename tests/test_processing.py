import io
import unittest
import zipfile
import cv2
import numpy as np
from src.processing import metrics, process, decode, demo_image, export, suggest


class ProcessingTests(unittest.TestCase):
    def test_large_pixel_difference(self):
        result = metrics(np.zeros((8, 8), np.uint8), np.full((8, 8), 255, np.uint8))
        self.assertEqual(result['MSE'], 65025)
        self.assertEqual(result['PSNR_dB'], 0)

    def test_identity_and_small_image(self):
        image = np.arange(9, dtype=np.uint8).reshape(3, 3)
        result = metrics(image, image)
        self.assertEqual(result['SSIM'], 1)
        self.assertTrue(np.isinf(result['PSNR_dB']))

    def test_constant_image(self):
        image = np.full((8, 8), 100, np.uint8)
        result = process(image)
        np.testing.assert_array_equal(result['Etirement'], image)
        np.testing.assert_array_equal(result['Gamma'], image)

    def test_invalid_file_and_16bit(self):
        with self.assertRaises(ValueError):
            decode(b'not an image')
        _, data = cv2.imencode('.png', np.zeros((8, 8), np.uint16))
        with self.assertRaises(ValueError):
            decode(data.tobytes())

    def test_export_roundtrip(self):
        images = process(demo_image())
        with zipfile.ZipFile(io.BytesIO(export(images, {'gamma': 1}))) as archive:
            self.assertEqual(len(archive.namelist()), 9)
            np.testing.assert_array_equal(decode(archive.read('CLAHE.png')), images['CLAHE'])
            self.assertIn('SSIM', archive.read('metriques.csv').decode('utf-8-sig'))

    def test_gamma_direction(self):
        image = np.full((8, 8), 128, np.uint8)
        self.assertGreater(process(image, gamma=0.5)['Gamma'].mean(), 128)
        self.assertLess(process(image, gamma=2.0)['Gamma'].mean(), 128)

    def test_parameters_out_of_range(self):
        for kwargs in ({'clip': 0}, {'grid': 1}, {'gamma': 10}):
            with self.assertRaises(ValueError):
                process(demo_image(), **kwargs)

    def test_suggest_thresholds(self):
        flat = np.full((16, 16), 100, np.uint8)
        self.assertEqual(suggest(flat), (4.0, 12))
        medium = np.tile(np.array([60, 140], np.uint8), (16, 8))  # écart-type 40
        self.assertEqual(suggest(medium), (2.0, 8))
        strong = np.tile(np.array([0, 255], np.uint8), (16, 8))
        self.assertEqual(suggest(strong), (1.2, 4))

    def test_color_image_converted_to_gray(self):
        color = np.zeros((8, 8, 3), np.uint8)
        color[..., 2] = 200
        _, data = cv2.imencode('.png', color)
        gray = decode(data.tobytes())
        self.assertEqual(gray.ndim, 2)


if __name__ == '__main__':
    unittest.main()
