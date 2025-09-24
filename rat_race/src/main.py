from game_entities import *
from cards import *
import random

def choose_profession():
    print("Choose your profession:")
    for i, profession_name in enumerate(PROFESSIONS.keys(), 1):
        print(f"{i}. {profession_name}")

    choice = 0
    while choice not in range(1, len(PROFESSIONS) + 1):
        try:
            choice = int(input(f"Enter the number of your choice (1-{len(PROFESSIONS)}): "))
        except ValueError:
            print("Invalid input. Please enter a number.")

    profession_name = list(PROFESSIONS.keys())[choice - 1]
    return PROFESSIONS[profession_name]

def print_financial_statement(player):
    print("\n--- Your Financial Statement ---")
    print(f"CASH: ${player.cash:.2f}")
    print("\nINCOME:")
    for key, value in player.financial_statement.income.items():
        print(f"  {key}: ${value:.2f}")
    print(f"  TOTAL INCOME: ${player.financial_statement.total_income():.2f}")
    print("\nEXPENSES:")
    for key, value in player.financial_statement.expenses.items():
        print(f"  {key}: ${value:.2f}")
    print(f"  TOTAL EXPENSES: ${player.financial_statement.total_expenses():.2f}")
    print("\nASSETS:")
    # a bit of a hack to not show savings as an asset in this view
    for key, value in player.financial_statement.assets.items():
        if key != "Savings":
            print(f"  {key}: ${value:.2f}")
    print("\nLIABILITIES:")
    for key, value in player.financial_statement.liabilities.items():
        print(f"  {key}: ${value:.2f}")
    print("---------------------------------")
    print(f"MONTHLY CASH FLOW: ${player.financial_statement.monthly_cash_flow():.2f}")
    print("---------------------------------")


def pay_down_debt(player):
    print("\n--- Pay Down Debt ---")
    if not player.financial_statement.liabilities:
        print("You have no debt to pay down.")
        return

    print("Your Liabilities:")
    liabilities = list(player.financial_statement.liabilities.items())
    for i, (name, amount) in enumerate(liabilities):
        print(f"{i+1}. {name}: ${amount:.2f}")

    try:
        choice = int(input("Which debt do you want to pay down? (Enter number): ")) - 1
        if not 0 <= choice < len(liabilities):
            print("Invalid choice.")
            return

        debt_name, debt_amount = liabilities[choice]

        amount_to_pay = float(input(f"How much of the ${debt_amount:.2f} do you want to pay? (increments of $1000): "))

        if amount_to_pay > player.cash:
            print("You don't have enough cash.")
            return
        if amount_to_pay > debt_amount:
            amount_to_pay = debt_amount
        if amount_to_pay % 1000 != 0 and amount_to_pay != debt_amount:
            print("You must pay in increments of $1000.")
            return

        player.cash -= amount_to_pay
        player.financial_statement.liabilities[debt_name] -= amount_to_pay

        expense_reduction = (amount_to_pay / 1000) * 10
        if "Student Loan" in debt_name:
            player.financial_statement.expenses["Student Loan Payment"] -= expense_reduction
        elif "Car Loan" in debt_name:
            player.financial_statement.expenses["Car Payment"] -= expense_reduction
        else:
            player.financial_statement.expenses["Other Expenses"] -= expense_reduction


        if player.financial_statement.liabilities[debt_name] <= 0:
            del player.financial_statement.liabilities[debt_name]

        print(f"You paid ${amount_to_pay:.2f} towards {debt_name}.")

    except ValueError:
        print("Invalid input.")


def take_loan(player):
    print("\n--- Take a Loan ---")
    try:
        amount = float(input("How much do you want to borrow? (increments of $1000): "))
        if amount % 1000 != 0:
            print("You can only borrow in increments of $1000.")
            return

        player.cash += amount
        loan_name = "Bank Loan"
        if loan_name in player.financial_statement.liabilities:
            player.financial_statement.liabilities[loan_name] += amount
        else:
            player.financial_statement.liabilities[loan_name] = amount

        player.financial_statement.expenses["Other Expenses"] += (amount / 1000) * 10
        print(f"You borrowed ${amount:.2f}. Your monthly expenses increased.")

    except ValueError:
        print("Invalid input.")

def draw_opportunity_card(game):
    player = game.player
    print("\n--- Draw Opportunity Card ---")

    deck = game.small_deals_deck if player.cash < 5000 else game.big_deals_deck
    card = deck.draw()

    if not card:
        print("No cards in the deck.")
        return

    print(f"You drew: {card.description}")
    print(f"Cost: ${card.cost}, Down Payment: ${card.down_payment}, Cash Flow: ${card.cash_flow}/mo")

    if player.cash < card.down_payment:
        print("You don't have enough cash for the down payment.")
        return

    choice = input("Do you want to take this opportunity? (y/n): ").lower()
    if choice == 'y':
        player.cash -= card.down_payment
        player.financial_statement.income["Passive Income"] += card.cash_flow
        if card.name not in player.financial_statement.assets:
            player.financial_statement.assets[card.name] = card.cost
        else: # e.g. buying more stock
            player.financial_statement.assets[card.name] += card.cost

        if card.liability_amount > 0:
            if card.liability_name in player.financial_statement.liabilities:
                player.financial_statement.liabilities[card.liability_name] += card.liability_amount
            else:
                player.financial_statement.liabilities[card.liability_name] = card.liability_amount
        print("Deal accepted!")
    else:
        print("You passed on the opportunity.")

def handle_life_event_card(game):
    player = game.player
    print("\n--- A Life Event Occurs! ---")
    card = game.life_event_deck.draw()
    print(f"Event: {card.description}")

    player.cash -= card.cost
    player.financial_statement.expenses["Other Expenses"] += card.expense_change

    if card.cost > 0:
        print(f"You paid ${card.cost:.2f}.")
    if card.expense_change > 0:
        print(f"Your monthly expenses have increased by ${card.expense_change:.2f}.")

def handle_market_card(game):
    player = game.player
    print("\n--- Market Event! ---")
    card = game.market_deck.draw()
    print(f"Event: {card.description}")

    if card.asset_name and card.asset_name in player.financial_statement.assets:
        choice = input(f"Do you want to sell your {card.asset_name} for ${card.sell_price:.2f}? (y/n): ").lower()
        if choice == 'y':
            player.cash += card.sell_price
            # This is a simplification. We should remove the asset's cashflow and liabilities too.
            del player.financial_statement.assets[card.asset_name]
            print(f"You sold {card.asset_name}!")


def main():
    print("Welcome to The Rat Race!")

    chosen_profession = choose_profession()
    player = Player(chosen_profession)
    game = Game(player)

    print(f"\nYou have chosen to be a {player.profession.name}.")
    print_financial_statement(player)

    while True:
        print(f"\n--- Turn {game.turn} ---")

        # Life Event Phase
        if random.choice([True, False]): # 50% chance each turn
            handle_life_event_card(game)

        # Market Event Phase
        if game.turn % 3 == 0:
            handle_market_card(game)

        # Payday Phase
        print("\nIt's Payday!")
        total_income = player.financial_statement.total_income()
        total_expenses = player.financial_statement.total_expenses()
        player.cash += total_income
        player.cash -= total_expenses

        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expenses: ${total_expenses:.2f}")
        print(f"Cash on hand: ${player.cash:.2f}")

        # Check for bankruptcy (Losing Condition)
        if player.cash <= 0:
            print("\n--- GAME OVER ---")
            print("You have run out of cash and declared bankruptcy.")
            print(f"You survived {game.turn} turns.")
            break

        # Action Phase
        action_taken = False
        while not action_taken:
            print("\nAction Phase")
            print("1. Draw Opportunity Card")
            print("2. Pay Down Debt")
            print("3. Take a Loan")
            print("4. View Financial Statement")
            print("5. Next Turn")

            choice = input("Enter your choice: ")

            if choice == "1":
                draw_opportunity_card(game)
                action_taken = True # Per the design, only one opportunity card per turn
            elif choice == "2":
                pay_down_debt(player)
            elif choice == "3":
                take_loan(player)
            elif choice == "4":
                print_financial_statement(player)
            elif choice == "5":
                action_taken = True
            else:
                print("Invalid choice. Please try again.")

        # Check for financial freedom (Winning Condition)
        if player.financial_statement.income["Passive Income"] > player.financial_statement.total_expenses():
            print("\n--- CONGRATULATIONS! YOU HAVE WON! ---")
            print("Your passive income now exceeds your expenses.")
            print("You have achieved financial freedom and escaped the Rat Race!")
            print(f"It took you {game.turn} turns.")
            break

        game.turn += 1

if __name__ == "__main__":
    main()
