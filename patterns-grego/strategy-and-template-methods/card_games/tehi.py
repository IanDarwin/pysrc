"""Minimal The Eyes Have It game """
from card_library.card_deck import CardDeck
from card_library.face_card import FaceCard
from card_library.game_hand import GameHand, IScorer


class TheEyesHaveIt:
    def __init__(self):
        self.wins = 0
        self.losses = 0
        self.win_loss_points = 0

    def play_a_hand(self):
        deck = CardDeck()
        system_hand = GameHand()
        system_hand.scorer = TheEyesHaveItScorer()
        player_hand = GameHand()
        player_hand.scorer = TheEyesHaveItScorer()

        for i in range(0, 5):
            deck.shuffle()
            system_hand.insert(deck.deal())
            player_hand.insert(deck.deal())

        print("Player:", player_hand.score)
        print("System:", system_hand.score)
        diff = player_hand.score - system_hand.score
        self.win_loss_points += diff

        if diff > 0:
            print("You won by", diff, "points")
            self.wins += 1
        elif diff < 0:
            print("You lost by", -diff, "points")
            self.losses += 1
        else:
            print("Tied hand")
        player_hand.return_cards_to_deck(deck)
        system_hand.return_cards_to_deck(deck)


class TheEyesHaveItScorer(IScorer):
    @staticmethod
    def score(cards):
        """compute a score of hand"""
        eye_count = 0
        rank_count = 0
        for card in cards:
            if isinstance(card, FaceCard):
                eye_count += card.eyes
            else:
                rank_count += card.rank
        return rank_count * eye_count


if __name__ == "__main__":
    game = TheEyesHaveIt()
    game.play_a_hand()
