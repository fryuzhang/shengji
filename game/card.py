from typing import Dict
class Card:
    """
    A class representing a playing card
    
    Attributes:
    suit        :
    rank        : 
    point value : float
    """
    SUITS = ['hearts', 'diamonds', 'clubs', 'spades', 'joker']
    RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    JOKER_RANKS = ['small', 'big']
    
    # Unicode symbols for prettier display
    SUIT_SYMBOLS = Dict[str : str] {
        'hearts'    : '♥',
        'diamonds'  : '♦',
        'clubs'     : '♣',
        'spades'    : '♠',
        'joker'     : '🃏',
    }

    point_values = {
        '5'     : 5,
        '10'    : 10,
        'K'     : 10
    }



    pass