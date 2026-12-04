import unittest
from card_library.card_constants import Rank, Suit
from card_library.playing_card import PlayingCard


class TestPlayingCard(unittest.TestCase):

    def setUp(self) -> None:
        self.card = PlayingCard(Rank.ACE, Suit.SPADES)

    def test_creation(self):
        self.assertIsNotNone(self.card)

    def test_valid_rank(self):
        self.assertEqual(Rank.ACE, self.card.rank)

    def test_valid_suit(self):
        self.assertEqual(Suit.SPADES, self.card.suit)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            PlayingCard(0, Suit.CLUBS)

    def test_face_rank_in_playing_card(self):
        with self.assertRaises(ValueError):
            PlayingCard(Rank.KING, Suit.DIAMONDS)

    def test_invalid_suit(self):
        with self.assertRaises(ValueError):
            PlayingCard(2, 20)

    def test_to_string(self):
        self.assertEqual("XX", str(self.card))
        self.card.flip()
        self.assertEqual("A" + Suit.SPADE_SYMBOL, str(self.card))

    def test_flipping(self):
        self.assertFalse(self.card.face_up)
        self.card.flip()
        self.assertTrue(self.card.face_up)
