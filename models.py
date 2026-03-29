from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import validates
from config import db, bcrypt


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    _password_hash = db.Column(db.String(128), nullable=False)

    expenses = db.relationship('Expense', back_populates='user', cascade='all, delete-orphan')

    @hybrid_property
    def password_hash(self):
        raise AttributeError('Password hashes may not be viewed.')

    @password_hash.setter
    def password_hash(self, password):
        password_hash = bcrypt.generate_password_hash(password.encode('utf-8'))
        self._password_hash = password_hash.decode('utf-8')

    def authenticate(self, password):
        return bcrypt.check_password_hash(self._password_hash, password.encode('utf-8'))

    @validates('username')
    def validate_username(self, key, username):
        if not username or len(username) < 3:
            raise ValueError('Username must be at least 3 characters')
        return username

    def __repr__(self):
        return f'<User {self.username}>'


class Expense(db.Model):
    __tablename__ = 'expenses'

    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    user = db.relationship('User', back_populates='expenses')

    @validates('description')
    def validate_description(self, key, description):
        if not description or len(description) < 1:
            raise ValueError('Description is required')
        return description

    @validates('amount')
    def validate_amount(self, key, amount):
        if amount is None or amount <= 0:
            raise ValueError('Amount must be greater than 0')
        return amount

    @validates('category')
    def validate_category(self, key, category):
        valid_categories = ['Food', 'Transport', 'Entertainment', 'Shopping', 'Bills', 'Health', 'Other']
        if category not in valid_categories:
            raise ValueError(f'Category must be one of: {valid_categories}')
        return category

    def __repr__(self):
        return f'<Expense {self.description}: ${self.amount}>'