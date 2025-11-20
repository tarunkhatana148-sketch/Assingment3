# main.py
# Author: Tarun Khatana
# Date: 2025-11-20
# Assignment: Programming for Problem Solving Using Python - Assignment 03

from library import Library

def main():
    print("Library System — Tarun Khatana")
    lib=Library()
    while True:
        print("\n1.Add Book\n2.Register Member\n3.Borrow Book\n4.Return Book\n5.Report\n6.Exit")
        ch=input("Choice: ")
        try:
            if ch=='1':
                lib.add_book(input('Title:'),input('Author:'),input('ISBN:'))
            elif ch=='2':
                lib.register_member(input('Name:'),input('ID:'))
            elif ch=='3':
                lib.lend_book(input('Member ID:'),input('ISBN:'))
            elif ch=='4':
                lib.take_return(input('Member ID:'),input('ISBN:'))
            elif ch=='5':
                lib.print_report()
            elif ch=='6':
                break
        except Exception as e:
            print("Error:",e)

if __name__=='__main__':
    main()
