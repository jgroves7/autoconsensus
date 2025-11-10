from sqlalchemy.orm import declarative_base, relationship, Mapped, mapped_column
from sqlalchemy import Integer, BigInteger, String, Text, Date, JSON, Numeric, ForeignKey

Base = declarative_base()

class Source(Base):
    __tablename__ = "sources"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    base_url: Mapped[str] = mapped_column(String)

class Vehicle(Base):
    __tablename__ = "vehicles"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    year: Mapped[int] = mapped_column(Integer)
    make: Mapped[str] = mapped_column(String)
    model: Mapped[str] = mapped_column(String)
    trim: Mapped[str | None] = mapped_column(String, nullable=True)
    body: Mapped[str | None] = mapped_column(String, nullable=True)
    reviews = relationship("Review", back_populates="vehicle")

class Review(Base):
    __tablename__ = "reviews"
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    vehicle_id: Mapped[int] = mapped_column(ForeignKey("vehicles.id", ondelete="CASCADE"))
    source_id: Mapped[int | None] = mapped_column(ForeignKey("sources.id", ondelete="SET NULL"))
    source_url: Mapped[str | None] = mapped_column(Text)
    title: Mapped[str | None] = mapped_column(Text)
    body: Mapped[str | None] = mapped_column(Text)
    rating: Mapped[float | None] = mapped_column(Numeric(3,1))
    pros: Mapped[dict | None] = mapped_column(JSON)
    cons: Mapped[dict | None] = mapped_column(JSON)
    issues: Mapped[dict | None] = mapped_column(JSON)
    sentiments: Mapped[dict | None] = mapped_column(JSON)
    review_date: Mapped[Date | None]

    vehicle = relationship("Vehicle", back_populates="reviews")

