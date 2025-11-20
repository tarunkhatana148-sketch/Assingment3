# book.py
# Author: Tarun Khatana
# Date: 2025-11-20
# Assignment: Programming for Problem Solving Using Python - Assignment 03

from dataclasses import dataclass, asdict

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    available: bool = True
    borrow_count: int = 0

    def borrow(self):
        if not self.available:
            raise ValueError(f"Book '{self.title}' (ISBN: {self.isbn}) is currently not available.")
        self.available = False
        self.borrow_count += 1

    def return_book(self):
        self.available = True

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, d):
        return cls(
            title=d.get('title', ''),
            author=d.get('author', ''),
            isbn=d.get('isbn', ''),
            available=d.get('available', True),
            borrow_count=d.get('borrow_count', 0)
        )
