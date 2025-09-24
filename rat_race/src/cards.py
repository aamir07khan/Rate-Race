from dataclasses import dataclass, field
from typing import List, Any
import random

@dataclass
class Card:
    """Base class for all cards."""
    description: str

@dataclass
class OpportunityCard(Card):
    """A card representing an investment opportunity."""
    name: str
    cost: float
    down_payment: float
    cash_flow: float = 0
    asset_type: str = "asset"
    liability_name: str = ""
    liability_amount: float = 0


@dataclass
class MarketCard(Card):
    """A card representing a market event."""
    asset_name: str = ""
    sell_price: float = 0
    # This could affect assets, e.g., stock prices, real estate values.
    pass

@dataclass
class LifeEventCard(Card):
    """A card representing an unexpected life event ('Doodad')."""
    cost: float = 0
    expense_change: float = 0 # for permanent changes like having a baby

class Deck:
    """A class to represent a deck of cards."""
    def __init__(self, cards: List[Card]):
        self._cards = cards
        self.discard_pile = []
        self.shuffle()

    def shuffle(self):
        """Shuffles the deck."""
        random.shuffle(self._cards)

    def draw(self) -> Card:
        """Draws a card from the deck."""
        if not self._cards:
            if not self.discard_pile:
                return None # No cards left anywhere
            print("Reshuffling the discard pile.")
            self._cards.extend(self.discard_pile)
            self.discard_pile = []
            self.shuffle()

        card = self._cards.pop()
        self.discard_pile.append(card)
        return card

# Example Decks (will be expanded later)

small_deals_deck = Deck([
    OpportunityCard(name="OK4U Stock", description="Buy 100 shares of OK4U Tech stock at $10/share.", cost=1000, down_payment=1000, asset_type="stock"),
    OpportunityCard(name="Small Duplex", description="For Sale: Small Duplex. Solid tenant.", cost=40000, down_payment=4000, cash_flow=150, asset_type="real_estate", liability_name="Duplex Mortgage", liability_amount=36000),
])

big_deals_deck = Deck([
    OpportunityCard(name="Car Wash Franchise", description="Invest in a local car wash franchise.", cost=100000, down_payment=20000, cash_flow=1000, asset_type="business", liability_name="Business Loan", liability_amount=80000),
])

market_deck = Deck([
    MarketCard(description="A technology firm wants to buy all OK4U Tech shares for $30/share.", asset_name="OK4U Stock", sell_price=3000),
    MarketCard(description="A new mall is being built in the area. A buyer offers you $85,000 for your Small Duplex.", asset_name="Small Duplex", sell_price=85000),
    MarketCard(description="Recession: All business asset cash flow is reduced by 50% for 6 months."), # This will require more complex logic
])

life_event_deck = Deck([
    LifeEventCard(description="Your car's transmission failed. Pay $2,000 for repairs.", cost=2000),
    LifeEventCard(description="You decide you need a new luxury coffee machine. Cost: $500.", cost=500),
    LifeEventCard(description="Congratulations, you have a baby! Your expenses permanently increase by $400/month.", expense_change=400),
    LifeEventCard(description="Downsized! You lost your job. You receive no salary and must miss 2 turns."), # This will require more complex logic
])
