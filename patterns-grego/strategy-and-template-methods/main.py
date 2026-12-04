from card_games.tehi import TheEyesHaveIt
""" Project to demonstrate the """

game = TheEyesHaveIt()
hands = 10
for i in range(hands):
    game.play_a_hand()
    print()

print("Summary after", hands, "hands...")
print("    Wins:", game.wins)
print("  Losses:", game.losses)
print("Winnings:", game.win_loss_points)
