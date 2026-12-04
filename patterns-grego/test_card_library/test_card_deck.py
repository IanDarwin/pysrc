import unittest
from card_library.card_constants import Rank, Suit
from card_library.card_deck import CardDeck


class TestCardDeck(unittest.TestCase):

    def setUp(self):
        self.deck = CardDeck()

    def test_creation(self):
        self.assertIsNotNone(self.deck)

    def test_full_deck(self):
        self.assertEqual(52, self.deck.cards_remaining)

    def test_sorted_deck(self):
        temp = str(self.deck)[0: 14]
        self.assertEqual("A♣ 2♣ 3♣ 4♣ 5♣", temp)

    def test_dealing(self):
        card = self.deck.deal()
        self.assertEqual(51, self.deck.cards_remaining)
        self.assertEqual(Rank.KING, card.rank)
        self.assertEqual(Suit.SPADES, card.suit)
        self.assertFalse(card.face_up)
        card = self.deck.deal()
        self.assertEqual(50, self.deck.cards_remaining)

    def test_shuffling(self):
        self.deck.shuffle()
        temp = str(self.deck)[0: 14]
        self.assertNotEqual("A♣ 2♣ 3♣ 4♣ 5♣", temp)
