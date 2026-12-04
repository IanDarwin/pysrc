import unittest
from card_library.card_constants import Rank, Suit
from card_library.face_card import FaceCard


class TestFaceCard(unittest.TestCase):

    def setUp(self) -> None:
        self.card = FaceCard(Rank.JACK, Suit.HEARTS)

    def test_creation(self):
        self.assertIsNotNone(self.card)

    def test_valid_rank(self):
        self.assertEqual(Rank.JACK, self.card.rank)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            FaceCard(10, Suit.CLUBS)

    def test_to_string(self):
        self.assertEqual("XX", str(self.card))
        self.card.flip()
        self.assertEqual("J" + Suit.HEART_SYMBOL + '1', str(self.card))

    def test_eyes(self):
        self.assertEqual(1, self.card.eyes)
        self.card = FaceCard(Rank.QUEEN, Suit.HEARTS)
        self.assertEqual(2, self.card.eyes)
