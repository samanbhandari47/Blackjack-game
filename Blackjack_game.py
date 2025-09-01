import random
from art import asci_art

def card_deck():
    ''' Returns a random card from the deck '''
    cards = [11 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10 , 10 , 10 , 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    ''' Takes a list of cards and returns the score calculated from the cards '''
    if sum(cards) == 21 and len(cards) == 2:    
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)      
        cards.append(1)
    return sum(cards)     

def compare(u_score , d_score):
    if u_score == d_score:
        return "Its a Draw 🫠"
    elif d_score == 0:
        return "Dealer Wins!!, Dealer has Blackjack 💀"
    elif u_score == 0:
        return "You Win!!, You won with a Blackjack 🥳" 
    elif u_score > 21:
        return "You went over 21. You lose!! ☹️"
    elif d_score > 21:
        return"Dealer went over 21. You win!! 🥳"
    elif u_score > d_score:
        return "You win!! 🥳"
    else:
        return "You lose!! 💀"

def game():   
    print("Welcome to Blackjack!!")
    print(asci_art)
    users_cards = []
    dealers_cards = []
    dealers_score = -1   
    user_score = -1

    for i in range(2):       
        users_cards.append(card_deck())
        dealers_cards.append(card_deck())

    is_game_over = True
    while is_game_over :    
        user_score = calculate_score(users_cards)       
        dealers_score = calculate_score(dealers_cards)

        print(f"Your cards are: {users_cards} and current score is: {user_score}")
        print(f"Dealers cards are: {dealers_cards[0]}")

        if user_score == 0 or dealers_score == 0 or user_score > 21:
            is_game_over = False
        else:
            next_move = input("Do you want to hit or stand? Press 'Y' to hit and 'N' for stand: ").lower()
            if next_move == "y":   
                users_cards.append(card_deck()) 
            else:
                is_game_over = False  
            
    while dealers_score != 0 and dealers_score < 17:
        dealers_cards.append(card_deck())    
        dealers_score = calculate_score(dealers_cards)

    print(f"Your final hand: {users_cards} and final score: {user_score}")
    print(f"Dealers final hand: {dealers_cards} and final score: {dealers_score}")
    print(compare(user_score, dealers_score))

while input("Do you wanna play Blackjack? Type 'Y' or 'N': ").lower() == "y":
    print("\n" * 20)
    game()