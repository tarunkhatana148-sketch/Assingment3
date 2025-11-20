# library.py
# Author: Tarun Khatana
# Date: 2025-11-20
# Assignment: Programming for Problem Solving Using Python - Assignment 03

import os
import json
from typing import Dict, Optional
from book import Book
from member import Member

DATA_DIR = os.path.join(os.getcwd(), 'library_system_data')
BOOKS_FILE = os.path.join(DATA_DIR, 'books.json')
MEMBERS_FILE = os.path.join(DATA_DIR, 'members.json')

class Library:
    def __init__(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.load()

    def save(self):
        with open(BOOKS_FILE, 'w') as f:
            json.dump({isbn:b.to_dict() for isbn,b in self.books.items()}, f, indent=2)
        with open(MEMBERS_FILE,'w') as f:
            json.dump({mid:m.to_dict() for mid,m in self.members.items()}, f, indent=2)

    def load(self):
        if os.path.exists(BOOKS_FILE):
            with open(BOOKS_FILE) as f:
                data=json.load(f)
            self.books={isbn:Book.from_dict(d) for isbn,d in data.items()}
        else:
            self._seed_books()

        if os.path.exists(MEMBERS_FILE):
            with open(MEMBERS_FILE) as f:
                data=json.load(f)
            self.members={mid:Member.from_dict(d) for mid,d in data.items()}
        else:
            self._seed_members()

        self.save()

    def _seed_books(self):
        sample=[
            Book('Introduction to Python','A. Author','ISBN1001'),
            Book('Data Structures','B. Writer','ISBN1002'),
            Book('Machine Learning Basics','C. Researcher','ISBN1003')
        ]
        self.books={b.isbn:b for b in sample}

    def _seed_members(self):
        sample=[
            Member('Tarun Khatana','M001'),
            Member('Guest Student','M002')
        ]
        self.members={m.member_id:m for m in sample}

    def add_book(self,title,author,isbn):
        if isbn in self.books:
            raise ValueError("ISBN exists.")
        self.books[isbn]=Book(title,author,isbn)
        self.save()

    def register_member(self,name,member_id):
        if member_id in self.members:
            raise ValueError("Member exists.")
        self.members[member_id]=Member(name,member_id)
        self.save()

    def lend_book(self,member_id,isbn):
        m=self.members.get(member_id)
        b=self.books.get(isbn)
        if not m or not b: raise ValueError("Invalid details.")
        if not b.available: raise ValueError("Not available.")
        b.borrow()
        m.borrow_book(isbn)
        self.save()

    def take_return(self,member_id,isbn):
        m=self.members.get(member_id)
        b=self.books.get(isbn)
        if not m or not b: raise ValueError("Invalid details.")
        m.return_book(isbn)
        b.return_book()
        self.save()

    def most_borrowed_book(self)->Optional[Book]:
        if not self.books: return None
        return max(self.books.values(), key=lambda b:b.borrow_count)

    def total_active_members(self): return len(self.members)

    def number_of_books_currently_borrowed(self):
        return sum(1 for b in self.books.values() if not b.available)

    def print_report(self):
        print("\n=== Library Report ===")
        mb=self.most_borrowed_book()
        if mb: print(f"Most Borrowed: {mb.title} — {mb.borrow_count} times")
        print(f"Members: {self.total_active_members()}")
        print(f"Borrowed Now: {self.number_of_books_currently_borrowed()}")
