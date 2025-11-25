from PyQt5 import QtWidgets, uic
import sys
app=QtWidgets.QApplication(sys.argv)
import sqlite3
window=uic.loadUi(r"C:\Users\ranah\Downloads\registration.ui")


con = sqlite3.connect("xxxx.db")

cur = con.cursor()
window.show()
cur.execute("""

CREATE TABLE IF NOT EXISTS registration(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,
    email TEXT NOT NULL,
    username TEXT NOT NULL,
    phone varchar(11) NOT NULL,
    password TEXT NOT NULL,
    cnfrmpassword TEXT NOT NULL,
    gender TEXT NOT NULL,

    dateofbirth date not null,

    address TEXT not null

)

""")
def loginscr():
    global window

    username1=window.lineEdit_username.text()
    password1=window.lineEdit_password.text()
    cur.execute("SELECT password FROM registration WHERE username = ?", (username1,))
    row = cur.fetchone()

    if row is None:
        QtWidgets.QMessageBox.information(window, "Not found", "No user with this username.")
    else:
        db_password = row[0]
        if db_password == password1:
            window.close()
            window = uic.loadUi(r"C:\Users\ranah\PycharmProjects\PythonProject\dashboard.ui")
            window.show()
        else:
            QtWidgets.QMessageBox.information(window, "error", "wrong info.")


def insertinto_db():
    global window
    name1 = window.lineEdit_fullname.text()
    username1 = window.lineEdit_username.text()
    email1 = window.lineEdit_email.text()
    phone1 = window.lineEdit_phone.text()
    password1 = window.lineEdit_password.text()
    cnfrmpassword1 = window.lineEdit_confirmPassword.text()
    gender1 = window.comboBox_gender.currentText()
    dateofbirth1 = window.dateEdit_dob.date().toString("yyyy-MM-dd")

    address1 = window.textEdit_address.toPlainText()
    try:
        required_fields = [
            ("Full name", name1),
            ("Username", username1),
            ("Email", email1),
            ("Phone", phone1),
            ("Password", password1),
            ("Confirm password", cnfrmpassword1),
            ("Gender", gender1),
            ("Address", address1),
        ]

        empty_labels = [label for (label, value) in required_fields if value == ""]
        if empty_labels:
            QtWidgets.QMessageBox.warning(
                window,
                "Missing information",
                f"Please fill these fields:{empty_labels}"
            )
            return


        if password1 != cnfrmpassword1:
            QtWidgets.QMessageBox.warning(
                window,
                "Password error",
                "Password and Confirm Password do not match."
            )
            return


        cur.execute("""insert into registration (name,email,username,phone,password,cnfrmpassword,gender,
                     dateofbirth,address) values(?,?,?,?,?,?,?,?,?) """,(name1,email1,username1,
                                                                         phone1,password1,cnfrmpassword1,gender1,dateofbirth1,address1))
        con.commit()
        QtWidgets.QMessageBox.information(window, "Registered successfully", "now login for services")

        window.close()
        window = uic.loadUi(r"C:\Users\ranah\PycharmProjects\PythonProject\loginn.ui")
        window.show()
        window.pushButton_login.clicked.connect(loginscr)

    except Exception as e:
        QtWidgets.QMessageBox.information(window, "error", f"wrong information{e}")



window.pushButton_register.clicked.connect(insertinto_db)

sys.exit(app.exec_())
