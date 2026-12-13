import unittest

from app import build_card
class TestDemo(unittest.TestCase):
    def test_card(self):
        widgets=build_card('Demo',100,92,86)['cardsV2'][0]['card']['sections'][0]['widgets']; self.assertEqual(widgets[2]['decoratedText']['text'],'92.0%'); self.assertEqual(widgets[3]['decoratedText']['text'],'At target')
        with self.assertRaises(ValueError): build_card('Demo',10,11,86)
        self.assertEqual(build_card('Demo',0,0,86)['cardsV2'][0]['card']['sections'][0]['widgets'][2]['decoratedText']['text'],'N/A')
