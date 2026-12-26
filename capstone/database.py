"""Tables and fictional sample data."""
import hashlib
import os

from sqlalchemy import ForeignKey, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

from capstone.config import DATABASE_URL, DEMO_PASSWORD

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    department: Mapped[str]
    semester: Mapped[int]
    classes_total: Mapped[int]
    classes_attended: Mapped[int]
    fee_total: Mapped[int]
    fee_paid: Mapped[int]


class LibraryLoan(Base):
    """No tool reads this table yet. Adding one is your week 5 exercise."""
    __tablename__ = "library_loans"
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    title: Mapped[str]
    due_date: Mapped[str]


class User(Base):
    __tablename__ = "users"
    username: Mapped[str] = mapped_column(primary_key=True)
    password_hash: Mapped[str]
    role: Mapped[str]  # "student" or "staff"
    student_id: Mapped[int | None]


def hash_password(password: str, salt: bytes | None = None) -> str:
    """Store a slow, salted hash. Never store the password itself."""
    salt = salt or os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${digest.hex()}"


def seed(db: Session) -> None:
    if db.get(Student, 101):
        return
    db.add_all([
        Student(id=101, name="Arun", department="Computer Science", semester=5,
                classes_total=100, classes_attended=85, fee_total=50000, fee_paid=40000),
        Student(id=102, name="Rahul", department="Electrical Engineering", semester=3,
                classes_total=100, classes_attended=70, fee_total=45000, fee_paid=45000),
    ])
    db.flush()
    db.add_all([
        LibraryLoan(student_id=101, title="Introduction to Algorithms", due_date="2027-01-15"),
        LibraryLoan(student_id=102, title="Circuit Analysis", due_date="2027-01-08"),
        User(username="arun", password_hash=hash_password(DEMO_PASSWORD), role="student", student_id=101),
        User(username="rahul", password_hash=hash_password(DEMO_PASSWORD), role="student", student_id=102),
        User(username="staff", password_hash=hash_password(DEMO_PASSWORD), role="staff", student_id=None),
    ])
    db.commit()


def prepare_database() -> None:
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        seed(db)
