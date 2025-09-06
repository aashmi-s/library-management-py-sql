# PYTHON PROJECT CODE VERSION 4

import mysql.connector as sqlcon

mycon = sqlcon.connect(host='localhost', user='root', passwd='JaYa129&130', database='Library')
if mycon.is_connected():
    print("Connection successful!")
mycur = mycon.cursor()


def addbook():
    bname = input("Enter book name:")
    bauthor = input("Enter authors's name:")
    code = int(input("Enter book code:"))
    total = int(input("Enter total books:"))
    data = (bname, bauthor, total, code)
    sql = "insert into Books values(%s,%s,%s,%s);"
    mycur.execute(sql, data)
    mycon.commit()
    print("\nBook Added Successfully.......\n\n")
    wait = input("\n\n\nPress Enter to continue......\n\n\n")
    main()


def issueb():
    Sn = input("Enter Student name:")
    r = int(input("Enter Reg no:"))
    code = int(input("Enter Book code:"))
    d = input("Enter date:")
    a = "insert into Issued values(%s,%s,%s,%s);"
    data = (Sn, r, code, d)
    mycur.execute(a, data)
    mycon.commit()
    print("\nBook issued successfully to:", Sn)
    wait = input("\n\n\nPress Enter to continue.........\n\n\n")
    main()


def returnb():
    Sn = input("Enter Student name:")
    r = int(input("Enter Reg no:"))
    code = int(input("Enter Book code:"))
    d = input("Enter date:")
    a = "insert into Returned values(%s,%s,%s,%s);"
    data = (Sn, r, code, d)
    mycur.execute(a, data)
    mycon.commit()
    print("Book Returned by:", Sn)
    wait = input('\n\n\nPress Enter to continue……\n\n\n')
    main()


def delbook():
    ac = int(input("Enter Book code:"))
    a = "delete from Books where bookcode=%s;"
    data = (ac,)
    mycur.execute(a, data)
    mycon.commit()
    print("Book deleted successfully")
    wait = input('\n\n\nPress enter to continue……\n\n\n')
    main()


def disbook():
    a = "select * from Books;"
    mycur.execute(a)
    myresult = mycur.fetchall()
    for i in myresult:
        print("Book name:", i[0])
        print("Author:", i[1])
        print("Book code:", i[2])
        print("Total:", i[3])
        print('\n\n')

    wait = input('\n\n\nPress enter to continue……\n\n\n')
    main()


def report_issued_books():
    a = "select * from Issued;"
    mycur.execute(a)
    myresult = mycur.fetchall()
    print(myresult)
    wait = input('\n\n\nPress enter to continue……\n\n\n')
    main()


def report_return_books():
    a = "select * from Returned;"
    mycur.execute(a)
    myresult = mycur.fetchall()
    print(myresult)
    wait = input('\n\n\nPress enter to continue……\n\n\n')
    main()


def main():
    print("""LIBRARY MANAGEMENT SYSTEM APPLICATION
          1.ADD BOOK
          2.ISSUE BOOK
          3.RETURN BOOK
          4.DELETE BOOK
          5.DISPLAY BOOKS
          6.REPORT ISSUED BOOKS
          7.REPORT RETURNED BOOKS
          8.EXIT PROGRAM
          """)
    choice = input("Enter Task No:")
    print('\n\n')
    if choice == '1':
        addbook()
    elif choice == '2':
        issueb()
    elif choice == '3':
        returnb()
    elif choice == '4':
        delbook()
    elif choice == '5':
        disbook()
    elif choice == '6':
        report_issued_books()
    elif choice == '7':
        report_return_books()
    elif (choice == '8'):
        print('\nThank you……………\n')
    else:
        print("Please try again………\n")
        main()


main()

