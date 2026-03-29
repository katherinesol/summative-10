from flask import request, session
from flask_restful import Resource
from sqlalchemy.exc import IntegrityError
from datetime import datetime

from config import app, db, api
from models import User, Expense
from schemas import UserSchema, ExpenseSchema

user_schema = UserSchema()
expense_schema = ExpenseSchema()


class Signup(Resource):
    def post(self):
        json = request.get_json()
        
        try:
            user = User(username=json.get('username'))
            user.password_hash = json.get('password')
            
            db.session.add(user)
            db.session.commit()
            
            session['user_id'] = user.id
            return user_schema.dump(user), 201
        
        except IntegrityError:
            db.session.rollback()
            return {'error': 'Username already exists'}, 422
        except ValueError as e:
            db.session.rollback()
            return {'error': str(e)}, 422


class Login(Resource):
    def post(self):
        json = request.get_json()
        username = json.get('username')
        password = json.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.authenticate(password):
            session['user_id'] = user.id
            return user_schema.dump(user), 200
        
        return {'error': 'Invalid username or password'}, 401


class Logout(Resource):
    def delete(self):
        if session.get('user_id'):
            session['user_id'] = None
            return {}, 204
        return {'error': 'Not logged in'}, 401


class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id')
        
        if user_id:
            user = User.query.filter_by(id=user_id).first()
            return user_schema.dump(user), 200
        
        return {'error': 'Not logged in'}, 401


class Expenses(Resource):
    def get(self):
        if not session.get('user_id'):
            return {'error': 'Unauthorized'}, 401
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        pagination = Expense.query.filter_by(user_id=session['user_id']).order_by(Expense.date.desc()).paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
        
        return {
            'page': pagination.page,
            'per_page': pagination.per_page,
            'total': pagination.total,
            'total_pages': pagination.pages,
            'items': [expense_schema.dump(expense) for expense in pagination.items]
        }, 200
    
    def post(self):
        if not session.get('user_id'):
            return {'error': 'Unauthorized'}, 401
        
        json = request.get_json()
        
        try:
            expense = Expense(
                description=json.get('description'),
                amount=json.get('amount'),
                category=json.get('category'),
                date=datetime.strptime(json.get('date'), '%Y-%m-%d').date(),
                user_id=session['user_id']
            )
            
            db.session.add(expense)
            db.session.commit()
            
            return expense_schema.dump(expense), 201
        
        except ValueError as e:
            db.session.rollback()
            return {'error': str(e)}, 422


class ExpenseById(Resource):
    def get(self, id):
        if not session.get('user_id'):
            return {'error': 'Unauthorized'}, 401
        
        expense = Expense.query.filter_by(id=id, user_id=session['user_id']).first()
        
        if not expense:
            return {'error': 'Expense not found'}, 404
        
        return expense_schema.dump(expense), 200
    
    def patch(self, id):
        if not session.get('user_id'):
            return {'error': 'Unauthorized'}, 401
        
        expense = Expense.query.filter_by(id=id, user_id=session['user_id']).first()
        
        if not expense:
            return {'error': 'Expense not found'}, 404
        
        json = request.get_json()
        
        try:
            if 'description' in json:
                expense.description = json['description']
            if 'amount' in json:
                expense.amount = json['amount']
            if 'category' in json:
                expense.category = json['category']
            if 'date' in json:
                expense.date = datetime.strptime(json['date'], '%Y-%m-%d').date()
            
            db.session.commit()
            return expense_schema.dump(expense), 200
        
        except ValueError as e:
            db.session.rollback()
            return {'error': str(e)}, 422
    
    def delete(self, id):
        if not session.get('user_id'):
            return {'error': 'Unauthorized'}, 401
        
        expense = Expense.query.filter_by(id=id, user_id=session['user_id']).first()
        
        if not expense:
            return {'error': 'Expense not found'}, 404
        
        db.session.delete(expense)
        db.session.commit()
        
        return {}, 204


api.add_resource(Signup, '/signup')
api.add_resource(Login, '/login')
api.add_resource(Logout, '/logout')
api.add_resource(CheckSession, '/check_session')
api.add_resource(Expenses, '/expenses')
api.add_resource(ExpenseById, '/expenses/<int:id>')


if __name__ == '__main__':
    app.run(port=5555, debug=True)