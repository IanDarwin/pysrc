"""
Primary definition of a playing card.
"""
from card_library.card_constants import Rank, Suit


class PlayingCard:
    """ PlayingCard class with rank and suit as integers, face_up as boolean. """

    def __init__(self, rank=None, suit=None, face_card=False):
        upper_rank = 10
        if face_card:
            upper_rank = Rank.KING
        if (rank is None) and not face_card or (rank < Rank.ACE) or (rank > upper_rank):
            raise ValueError(f'A rank between {Rank.ACE} and {upper_rank} must be provided.')
        self._rank = rank
        if (suit is None) or (suit < Suit.CLUBS) or (suit > Suit.SPADES):
            raise ValueError(f'A suit between {Suit.CLUBS} and {Suit.SPADES} must be provided.')
        self._suit = suit
        self.face_up = False

    def flip(self):
        self.face_up = not self.face_up

    def __str__(self):
        if not self.face_up:
            return "XX"
        return Rank.chars[self._rank] + Suit.chars[self._suit]

    @property
    def rank(self):
        return self._rank

    @property
    def suit(self):
        return self._suit


if __name__ == '__main__':
    print("Testing class PlayingCard")
    c1 = PlayingCard(rank=2, suit=Suit.DIAMONDS)
    c1.flip()
    print("ToString is:", c1)
    print("Rank is:", c1.rank)
    print("Suit is:", c1.suit)
    c2 = PlayingCard(Rank.ACE, Suit.SPADES)
    print("Face down ToString is:", c2)
