from faker import Faker
from datetime import date, timedelta
from random import randint, choice
from app import app
from models import db, User, Expense

fake = Faker()

expense_descriptions = {
    'Food': ['Groceries', 'Restaurant dinner', 'Coffee shop', 'Lunch', 'Fast food', 'Snacks', 'Takeout'],
    'Transport': ['Uber ride', 'Gas', 'Bus fare', 'Parking', 'Train ticket', 'Car wash', 'Toll'],
    'Entertainment': ['Netflix subscription', 'Movie tickets', 'Concert', 'Spotify', 'Video game', 'Books'],
    'Shopping': ['Amazon order', 'Clothing', 'Shoes', 'Electronics', 'Home decor', 'Gifts'],
    'Bills': ['Electric bill', 'Water bill', 'Internet', 'Phone bill', 'Rent', 'Insurance'],
    'Health': ['Pharmacy', 'Doctor visit', 'Gym membership', 'Vitamins', 'Dentist'],
    'Other': ['Haircut', 'Dry cleaning', 'Pet supplies', 'Donation', 'ATM fee']
}

categories = list(expense_descriptions.keys())

with app.app_context():
    print("Deleting all records...")
    Expense.query.delete()
    User.query.delete()

    print("Creating users...")
    users = []
    
    user1 = User(username="katherine")
    user1.password_hash = "password123"
    users.append(user1)
    
    user2 = User(username="testuser")
    user2.password_hash = "password123"
    users.append(user2)
    
    for i in range(3):
        user = User(username=fake.user_name())
        user.password_hash = "password123"
        users.append(user)
    
    db.session.add_all(users)
    db.session.commit()

    print("Creating expenses...")
    expenses = []
    
    for user in users:
        for i in range(15):
            category = choice(categories)
            expense = Expense(
                description=choice(expense_descriptions[category]),
                amount=round(randint(5, 500) + randint(0, 99) / 100, 2),
                category=category,
                date=date.today() - timedelta(days=randint(0, 90)),
                user_id=user.id
            )
            expenses.append(expense)
    
    db.session.add_all(expenses)
    db.session.commit()
    
    print(f"Created {len(users)} users and {len(expenses)} expenses.")
    print("Complete.")