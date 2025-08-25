from app import app, db, User

user_list = [
    User(f"temp_user{i}@test.com", f"Temp User{i}", "111","0") for i in range(60)
]

with app.app_context():
    db.session.add_all(user_list)
    db.session.commit()

