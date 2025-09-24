from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class Profession:
    name: str
    income: float
    taxes: float
    rent: float
    car_payment: float
    student_loan_payment: float
    other_expenses: float
    assets: Dict[str, float]
    liabilities: Dict[str, float]

PROFESSIONS = {
    "Doctor": Profession(
        name="Doctor",
        income=13200,
        taxes=3400,
        rent=2000,
        car_payment=400,
        student_loan_payment=800,
        other_expenses=3000,
        assets={"Cash": 400},
        liabilities={"Student Loan": 150000},
    ),
    "Teacher": Profession(
        name="Teacher",
        income=3300,
        taxes=600,
        rent=700,
        car_payment=100,
        student_loan_payment=50,
        other_expenses=1050,
        assets={"Cash": 500},
        liabilities={"Student Loan": 40000, "Car Loan": 4000},
    ),
    "Pilot": Profession(
        name="Pilot",
        income=9500,
        taxes=2200,
        rent=1500,
        car_payment=350,
        student_loan_payment=0,
        other_expenses=2000,
        assets={"Cash": 600},
        liabilities={"Retail Debt": 10000},
    ),
    "Mechanic": Profession(
        name="Mechanic",
        income=2500,
        taxes=400,
        rent=600,
        car_payment=150,
        student_loan_payment=0,
        other_expenses=800,
        assets={"Cash": 700},
        liabilities={"Car Loan": 5000},
    ),
    "Lawyer": Profession(
        name="Lawyer",
        income=7500,
        taxes=1800,
        rent=1200,
        car_payment=300,
        student_loan_payment=400,
        other_expenses=1500,
        assets={"Cash": 450},
        liabilities={"Student Loan": 70000},
    ),
}

class FinancialStatement:
    def __init__(self):
        self.income = {"Salary": 0, "Passive Income": 0}
        self.expenses = {"Taxes": 0, "Rent": 0, "Car Payment": 0, "Student Loan Payment": 0, "Other Expenses": 0}
        self.assets = {"Savings": 0}
        self.liabilities = {"Student Loan": 0, "Car Loan": 0}

    def total_income(self):
        return sum(self.income.values())

    def total_expenses(self):
        return sum(self.expenses.values())

    def monthly_cash_flow(self):
        return self.total_income() - self.total_expenses()

class Player:
    def __init__(self, profession: Profession):
        self.profession = profession
        self.cash = profession.assets.get("Cash", 0)
        self.financial_statement = FinancialStatement()
        self.financial_statement.income["Salary"] = profession.income
        self.financial_statement.expenses = {
            "Taxes": profession.taxes,
            "Rent": profession.rent,
            "Car Payment": profession.car_payment,
            "Student Loan Payment": profession.student_loan_payment,
            "Other Expenses": profession.other_expenses,
        }
        self.financial_statement.assets["Savings"] = self.cash
        self.financial_statement.liabilities = profession.liabilities.copy()

from cards import small_deals_deck, big_deals_deck, market_deck, life_event_deck

class Game:
    def __init__(self, player: Player):
        self.player = player
        self.turn = 1
        self.small_deals_deck = small_deals_deck
        self.big_deals_deck = big_deals_deck
        self.market_deck = market_deck
        self.life_event_deck = life_event_deck
