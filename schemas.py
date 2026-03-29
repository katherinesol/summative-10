from marshmallow import Schema, fields


class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True)


class ExpenseSchema(Schema):
    id = fields.Int(dump_only=True)
    description = fields.Str(required=True)
    amount = fields.Float(required=True)
    category = fields.Str(required=True)
    date = fields.Date(required=True)
    created_at = fields.DateTime(dump_only=True)
    user_id = fields.Int(dump_only=True)
    user = fields.Nested(UserSchema, dump_only=True)