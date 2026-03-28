import tornado.web
import json
from db import SessionLocal
from models import User, Profile
from auth import hash_password, verify_password, create_token, decode_token

class BaseHandler(tornado.web.RequestHandler):
    def get_current_user(self):
        token = self.request.headers.get("Authorization")
        if not token:
            return None
        data = decode_token(token)
        return data["user_id"] if data else None


# REGISTER
class RegisterHandler(BaseHandler):
    def post(self):
        db = SessionLocal()
        data = json.loads(self.request.body)

        if db.query(User).filter_by(email=data["email"]).first():
            self.write({"error": "Email already exists"})
            return

        user = User(
            name=data["name"],
            email=data["email"],
            password=hash_password(data["password"])
        )
        db.add(user)
        db.commit()

        self.write({"message": "Registered successfully"})


# LOGIN
class LoginHandler(BaseHandler):
    def post(self):
        db = SessionLocal()
        data = json.loads(self.request.body)

        user = db.query(User).filter_by(email=data["email"]).first()

        if not user or not verify_password(data["password"], user.password):
            self.write({"error": "Invalid credentials"})
            return

        token = create_token(user.id)
        self.write({"token": token})


# PROFILE CRUD
class ProfileHandler(BaseHandler):

    def post(self):
        user_id = self.get_current_user()
        if not user_id:
            self.write({"error": "Unauthorized"})
            return

        db = SessionLocal()
        data = json.loads(self.request.body)

        profile = Profile(
            user_id=user_id,
            age=data["age"],
            gender=data["gender"],
            religion=data["religion"],
            city=data["city"]
        )
        db.add(profile)
        db.commit()

        self.write({"message": "Profile created"})


    def get(self):
        db = SessionLocal()
        profiles = db.query(Profile).all()

        result = []
        for p in profiles:
            result.append({
                "user_id": p.user_id,
                "age": p.age,
                "gender": p.gender,
                "religion": p.religion,
                "city": p.city
            })

        self.write({"profiles": result})


    def put(self):
        user_id = self.get_current_user()
        db = SessionLocal()
        data = json.loads(self.request.body)

        profile = db.query(Profile).filter_by(user_id=user_id).first()

        if not profile:
            self.write({"error": "Profile not found"})
            return

        # 🔒 only owner can update
        if profile.user_id != user_id:
            self.write({"error": "Not allowed"})
            return

        profile.age = data["age"]
        profile.city = data["city"]
        profile.religion = data["religion"]

        db.commit()

        self.write({"message": "Profile updated"})


    def delete(self):
        user_id = self.get_current_user()
        db = SessionLocal()

        profile = db.query(Profile).filter_by(user_id=user_id).first()

        if not profile:
            self.write({"error": "Profile not found"})
            return

        # 🔒 only owner
        if profile.user_id != user_id:
            self.write({"error": "Not allowed"})
            return

        db.delete(profile)
        db.commit()

        self.write({"message": "Profile deleted"})


# SEARCH FILTER
class SearchHandler(BaseHandler):
    def get(self):
        db = SessionLocal()

        age_min = self.get_argument("age_min", None)
        age_max = self.get_argument("age_max", None)
        city = self.get_argument("city", None)
        religion = self.get_argument("religion", None)

        query = db.query(Profile)

        if age_min:
            query = query.filter(Profile.age >= int(age_min))
        if age_max:
            query = query.filter(Profile.age <= int(age_max))
        if city:
            query = query.filter(Profile.city == city)
        if religion:
            query = query.filter(Profile.religion == religion)

        profiles = query.all()

        result = []
        for p in profiles:
            result.append({
                "age": p.age,
                "city": p.city,
                "religion": p.religion
            })

        self.write({"profiles": result})