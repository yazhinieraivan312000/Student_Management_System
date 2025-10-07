from tkinter import *
from tkinter import ttk
import tkinter.messagebox as msg



root=Tk()
root.geometry('400x350')
root.title("student management system")

import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sampledatabase")

mycursor=mydb.cursor()
def add():
    student_id=e1.get()
    student_name=e2.get()
    student_mobile=e3.get()
    student_address=e4.get()
    sql = "INSERT INTO student (ID,NAME,MOBILE_NO,ADDRESS	) VALUES (%s, %s,%s,%s)"
    val = (student_id,student_name,student_mobile,student_address)
    mycursor.execute(sql, val)
    mydb.commit()
    msg.showinfo("Hello","One Record Inserted")

def update():
    student_id = e1.get()
    student_name = e2.get()
    student_mobile = e3.get()
    student_address = e4.get()
    sql = "UPDATE student SET NAME=%s,MOBILE_NO=%s,ADDRESS = %s WHERE Id = %s"
    val = ( student_name, student_mobile, student_address,student_id)
    mycursor.execute(sql, val)
    mydb.commit()
    msg.showinfo("Hello", "One Record Updated")

def delete():
    student_id = e1.get()

    mycursor = mydb.cursor()
    sql = "DELETE FROM student WHERE ID =%s"
    val = ( student_id,)
    mycursor.execute(sql,val)
    mydb.commit()
    msg.showinfo("Hello", "One Record deleted")

def show():

    for row in lb.get_children():
        lb.delete(row)
    mycursor = mydb.cursor()
    sql = "SELECT ID,NAME,MOBILE_NO,ADDRESS FROM student"
    mycursor.execute(sql)
    records = mycursor.fetchall()
    for i,(ID,NAME,MOBILE_NO,ADDRESS)in enumerate (records,start=1):
        lb.insert("","end",values=(ID,NAME,MOBILE_NO,ADDRESS))











l1=Label(root,text="Student_Id")
e1=Entry(root)
l2=Label(root,text="Student_Name")
e2=Entry(root)
l3=Label(root,text="Student_Mobile")
e3=Entry(root)
l4=Label(root,text="Student_Address")
e4=Entry(root)
b1=Button(root,text="ADD",command=add)
b2=Button(root,text="SHOW",command=show)
b3=Button(root,text="UPDATE",command=update)
b4=Button(root,text="DELETE",command=delete)

l1.grid(row=1,column=1)
e1.grid(row=1,column=2)
l2.grid(row=2,column=1)
e2.grid(row=2,column=2)
l3.grid(row=3,column=1)
e3.grid(row=3,column=2)
l4.grid(row=4,column=1)
e4.grid(row=4,column=2)
b1.grid(row=5,column=1)
b2.grid(row=6,column=1)
b3.grid(row=5,column=2)
b4.grid(row=6,column=2)



lb=Listbox(root,width=200,height=20)
cols=("Id","Name","Mobile_no","Address")
lb=ttk.Treeview(root,columns=cols,show="headings")
for col in cols:
    lb.heading(col,text=col)
    lb.grid(row=7 ,column=1,columnspan=2)





















root.mainloop()