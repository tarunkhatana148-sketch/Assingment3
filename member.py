# member.py
# Author: Tarun Khatana
# Date: 2025-11-20
# Assignment: Programming for Problem Solving Using Python - Assignment 03

from dataclasses import dataclass, asdict, field
from typing import List

@dataclass
class Member:
    name: str
    member_id: str
    borrowed_books: List[str] = field(default_factory=list)

    def borrow_book(self, isbn: str):
        if isbn in self.borrowed_books:
            raise ValueError(f"Member '{self.name}' already borrowed ISBN {isbn}.")
        self.borrowed_books.append(isbn)

    def return_book(self, isbn: str):
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)
        else:
            raise ValueError(f"ISBN {isbn} not found in borrowed list.")

    def list_books(self):
        return list(self.borrowed_books)

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, d):
        return cls(
            name=d.get('name',''),
            member_id=d.get('member_id',''),
            borrowed_books=d.get('borrowed_books',[])
        )
