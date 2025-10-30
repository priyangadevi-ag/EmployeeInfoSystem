          

import pyodbc

class detail:
    def __init__(self, host, user, password, database):
        self.host = host           # This is your server name, e.g., 'LAPTOP-I0M119CN'
        self.user = user           # Not used if you're using Trusted Connection
        self.password = password   # Not used if you're using Trusted Connection
        self.database = database   # Your database name, e.g., 'employee'

    def connection(self):
        self.connection = pyodbc.connect(
            'DRIVER={SQL Server};'
            f'SERVER={self.host};'
            f'DATABASE={self.database};'
            'Trusted_Connection=yes;'
        )
    def execute_query(self, query, params=(), fetch=False):
        cursor = self.connection.cursor()
        cursor.execute(query, params)
        if fetch:
            return cursor.fetchall()
        else:
            self.connection.commit()


    def login(self,login_id,password):
         mycursor=self.connection.cursor()
         mycursor.execute("SELECT*FROM login WHERE login_id=? AND password=?",(login_id,password))
         result=mycursor.fetchone()
         if result:
             return True
         else:
             return False


    def insert_no(self, id, nam, no):
    # Check if record with this entry_id already exists
        check_sql = "SELECT * FROM form WHERE entry_id=?"
        result = self.execute_query(check_sql, (id,), fetch=True)

        if result:
            print("Record already exists. Use update option instead.")
        else:
            insert_sql = "INSERT INTO form (entry_id, name, phone) VALUES (?, ?, ?)"
            self.execute_query(insert_sql, (id, nam, no))
            print("Phone number inserted successfully.")


    def insert_mail(self, id, nam, mail):
    # Step 1: Check if email already exists
        check_sql = "SELECT email FROM form WHERE entry_id=? AND name=?"
        result = self.execute_query(check_sql, (id, nam), fetch=True)

        if result:
            existing_email = result[0][0]
            if existing_email:
                print("Email already inserted.")
                return
            else:
                # Step 2: Email is NULL, so update
                update_sql = "UPDATE form SET email=? WHERE entry_id=? AND name=?"
                self.execute_query(update_sql, (mail, id, nam))
                print("Email inserted successfully.")

                # Step 3: Show updated record
                select_sql = "SELECT * FROM form WHERE entry_id=? AND name=?"
                updated = self.execute_query(select_sql, (id, nam), fetch=True)
                for row in updated:
                    print(row)
        else:
            print("Invalid or no matching record.")


    def insert_ann(self, id, nam, an):
        check_sql = "SELECT anniversary FROM form WHERE entry_id=? AND name=?"
        result = self.execute_query(check_sql, (id, nam), fetch=True)

        if result:
            existing = result[0][0]
            if existing:
                print("Anniversary already inserted.")
                return
            else:
                update_sql = "UPDATE form SET anniversary=? WHERE entry_id=? AND name=?"
                self.execute_query(update_sql, (an, id, nam))
                print("Anniversary inserted successfully.")

                select_sql = "SELECT * FROM form WHERE entry_id=? AND name=?"
                updated = self.execute_query(select_sql, (id, nam), fetch=True)
                for row in updated:
                    print(row)
        else:
            print("Invalid or no matching record.")


    def insert_bday(self, id, nam, bday):
        check_sql = "SELECT birthday FROM form WHERE entry_id=? AND name=?"
        result = self.execute_query(check_sql, (id, nam), fetch=True)

        if result:
            existing = result[0][0]
            if existing:
                print("Birthday already inserted.")
                return
            else:
                update_sql = "UPDATE form SET birthday=? WHERE entry_id=? AND name=?"
                self.execute_query(update_sql, (bday, id, nam))
                print("Birthday inserted successfully.")

                select_sql = "SELECT * FROM form WHERE entry_id=? AND name=?"
                updated = self.execute_query(select_sql, (id, nam), fetch=True)
                for row in updated:
                    print(row)
        else:
            print("Invalid or no matching record.")


        

    def insert_reminder(self, id, nam, rmd,rmt):
        check_sql = "SELECT reminder_date, reminder_text FROM form WHERE entry_id=? AND name=?"
        result = self.execute_query(check_sql, (id, nam), fetch=True)

        if result:
            existing_date, existing_text = result[0]
            if existing_date and existing_text:
                print("Reminder already inserted.")
                return

            else:
                update_sql = "UPDATE form SET reminder_date=?, reminder_text=? WHERE entry_id=? AND name=?"
                self.execute_query(update_sql, (rmd, rmt, id, nam))
                print("Reminder inserted successfully.")

                select_sql = "SELECT * FROM form WHERE entry_id=? AND name=?"
                updated = self.execute_query(select_sql, (id, nam), fetch=True)
                for row in updated:
                    print(row)
        else:
            print("Invalid or no matching record.")


    def insert_add(self, id, nam, st, ct, stt, cn, pin):
    # Step 1: Check if address already exists
        check_sql = "SELECT street, city, state, country, pincode FROM form WHERE entry_id=? AND name=?"
        result = self.execute_query(check_sql, (id, nam), fetch=True)

        if result:
            street, city, state, country, pincode = result[0]
            if all([street, city, state, country, pincode]):
                print("Address already inserted.")
                return
            else:
                # Step 2: Perform the update
                update_sql = "UPDATE form SET street=?, city=?, state=?, country=?, pincode=? WHERE entry_id=? AND name=?"
                self.execute_query(update_sql, (st, ct, stt, cn, pin, id, nam))
                print("Address inserted successfully.")

                # Step 3: Show updated record
                select_sql = "SELECT * FROM form WHERE entry_id=? AND name=?"
                updated = self.execute_query(select_sql, (id, nam), fetch=True)
                for row in updated:
                    print(row)
        else:
            print("Invalid or no matching record.")




    def check_no(self,id,nam,no):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND phone=?"
        mycursor.execute(sql,(id,nam,no))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Data doesn't exist")

    def check_mail(self,id,nam,mail):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND email=?"
        mycursor.execute(sql,(id,nam,mail))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Invalid data or Data doesn't exist")
    

    def check_ann(self,id,nam,an):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND anniversary=?"
        mycursor.execute(sql,(id,nam,an))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Invalid data or Data doesn't exist")

    
    def check_bd(self,id,nam,bd):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND birthday=?"
        mycursor.execute(sql,(id,nam,bd))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Invalid data or Data doesn't exist")

            

    def check_rem(self,id,nam,rmd,rmt):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND reminder_date=? AND reminder_text=?"
        mycursor.execute(sql,(id,nam,rmd,rmt))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Invalid data or Data doesn't exist")

    def check_add(self,id,nam,st,ct,stt,cn,pin):
        mycursor=self.connection.cursor()
        sql="SELECT * FROM form WHERE entry_id=? AND name=? AND street=? AND city=? AND state=? AND country=? AND pincode=?"
        mycursor.execute(sql,(id,nam,st,ct,stt,cn,pin))
        result=mycursor.fetchall()
        if result:
            print("Data exist")
            for i in result:
                print(i)

        else:
            print("Invalid data or Data doesn't exist")

            


    def update_no(self,id,nam,no):
        mycursor=self.connection.cursor()
        sql="UPDATE form SET phone=? WHERE entry_id=? AND name=?"
        mycursor.execute(sql,(no,id,nam))
        self.connection.commit()

    def delete_no(self,id,nam,no):
        mycursor=self.connection.cursor()
        sql="DELETE FROM form WHERE entry_id=? AND name=? AND phone=?"
        mycursor.execute(sql,(id,nam,no,))
        self.connection.commit()

        

    def update_mail(self,id,nam,mail):
        mycursor=self.connection.cursor()
        sql="UPDATE form SET email=? WHERE entry_id=? AND name=?"
        mycursor.execute(sql,(mail,id,nam))
        self.connection.commit()


    def delete_mail(self,id,nam,mail):
        mycursor=self.connection.cursor()
        sql="DELETE FROM form WHERE entry_id=? AND name=? AND email=?"
        mycursor.execute(sql,(id,nam,mail,))
        self.connection.commit()

        

    def update_ann(self,id,nam,an):
        mycursor=self.connection.cursor()
        sql="UPDATE form SET anniversary=? WHERE entry_id=? AND name=?"
        mycursor.execute(sql,(an,id,nam))
        self.connection.commit()

    def delete_ann(self,an):
        mycursor=self.connection.cursor()
        sql="DELETE FROM form WHERE entry_id=? AND name=? AND tamilanniversary=?"
        mycursor.execute(sql,(id,nam,an,))
        self.connection.commit()

        

    def update_add(self,id,nam,st,ct,stt,cn,pin):
        mycursor=self.connection.cursor()
        sql="UPDATE form SET street=?, city=?, state=?, country=?, pincode=? WHERE entry_id=? AND name=?"
        mycursor.execute(sql,(st,ct,stt,cn,pin,id,nam))
        self.connection.commit()

    def delete_add(self,id,nam,ct):
        mycursor=self.connection.cursor()
        sql="DELETE FROM form WHERE  entry_id=? AND name=? AND city=?"
        mycursor.execute(sql,(id,nam,ct,))
        self.connection.commit()


db = detail("LAPTOP-I0M119CN", "", "", "employee")
db.connection()

login_id=input("Login id: ")
password=input("Password:" )
c=db.login(login_id,password)

if c:
    print("Login successfull")
    print("\nDATA ENTRY")
    while True:
        print("\na.New Register \nb.Verifying data \nc.Update or Delete \nQ.quit")
        choice=input("\nEnter choice: ")
        
        if choice=='a':
            print("\n1.Add phone \n2.Add email \n3.Add anniversary \n4.Add birthday \n5.Add reminder \n6.Add address")
            ch=int(input("To add: "))
            if ch==1:
                id=input("Entry id: ")
                nam=input("Name: ")
                no=input("Phone: ")
                db.insert_no(id,nam,no)

            elif ch==2:
                id=input("Entry id: ")
                nam=input("Name: ")
                mail=input("Email: ")
                db.insert_mail(id,nam,mail)

            elif ch==3:
                id=input("Entry id: ")
                nam=input("Name: ")
                an=input("Anniversary: ")
                db.insert_ann(id,nam,an)

            elif ch==4:
                id=input("Entry id: ")
                nam=input("Name: ")
                bd=input("Birthday: ")
                db.insert_bd(id,nam,bd)

            elif ch==5:
                id=input("Entry id: ")
                nam=input("Name: ")
                rmd=input("Reminder date: ")
                rmt=input("Reminder text: ")
                db.insert_rem(id,nam,rmd,rmt)

            elif ch==6:
                id=input("Entry id: ")
                nam=input("Name: ")
                st=input("Street: ")
                ct=input("City: ")
                stt=input("State: ")
                cn=input("Country: ")
                pin=input("Pincode: ")
                db.insert_add(id,nam,st,ct,stt,cn,pin)

            else:
                print("Invalid choice")

        elif choice=='b':
            print("\nVERIFYING DATA")
            print("1.Phone number \n2.Email \n3.Anniversary \n4.Birthday \n5.Reminders \n6.Address")
            c=int(input("\nTo verify: "))
            if c==1:
                id=input("Entry id: ")
                nam=input("Name: ")
                no=input("Phone number: ")
                db.check_no(id,nam,no)

            elif c==2:
                id=input("Entry id: ")
                nam=input("Name: ")
                mail=input("Email id: ")
                db.check_mail(id,nam,mail)

            elif c==3:
                id=input("Entry id: ")
                nam=input("Name: ")
                an=input("Anniversary: ")
                db.check_ann(id,nam,an)

            elif c==4:
                id=input("Entry id: ")
                nam=input("Name: ")
                bd=input("Birthday: ")
                db.check_bd(id,nam,bd)

            elif c==5:
                id=input("Entry id: ")
                nam=input("Name: ")
                rmd=input("Reminder date: ")
                rmt=input("Reminder text: ")
                db.check_rem(id,nam,rmd,rmt)

            elif c==6:
                id=input("Entry id: ")
                nam=input("Name: ")
                st=input("Street: ")
                ct=input("City: ")
                stt=input("State: ")
                cn=input("Country: ")
                pin=input("Pincode: ")
                db.check_add(id,nam,st,ct,stt,cn,pin)

            else:
                print("Invalid choice")

    
        elif choice=='c':
            print("\nUPDATE OR DELETE")
            print("u: Update \nd: Delete")
            choose=input("\nChoose to update(u) or too delete(d): ")
            if choose=='u':
                print("\n1.Phone number \n2.Email \n3.Anniversary \n4.Address")
                a=int(input("\nTo update: "))
                if a==1:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    no=input("Enter new number: ")
                    db.update_no(id,nam,no)
                
                elif a==2:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    mail=input("Enter new email: ")
                    db.update_mail(id,nam,mail)

                elif a==3:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    an=input("Enter new anniversary: ")
                    db.update_no(id,nam,an)

                elif a==4:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    st=input("Street: ")
                    ct=input("City: ")
                    stt=input("State: ")
                    cn=input("Country: ")
                    pin=input("Pincode: ")
                    db.update_add(id,nam,st,ct,stt,cn,pin)

                else:
                    print("Invalid choice")

            elif choose=='d':
                print("\n1.Phone number \n2.Email \n3.Anniversary \n4.Address")
                b=int(input("\nTo delete: "))
                if b==1:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    no=input("Phone number: ")
                    db.delete_no(id,nam,no)
                
                elif b==2:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    mail=input("Email: ")
                    db.delete_mail(id,nam,mail)

                elif b==3:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    an=input("Anniversary: ")
                    db.delete_no(id,nam,an)
  
                elif b==4:
                    id=input("Entry id: ")
                    nam=input("Name: ")
                    ct=input("City: ")
                    db.delete_add(id,nam,ct)

                else:
                    print("Invalid choice")

        elif choice=="Q":
            print("EXIT")
            break

        else:
            print("Invalid choice")

else:
    print("INVALID LOGIN ID OR PASSWORD")
