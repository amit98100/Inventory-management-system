from tkinter import *
from tkinter import ttk
from tkinter import messagebox


from tkcalendar import DateEntry
import pymysql

def connect_database():
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='1234',   # use password instead of passwd for clarity
            database='inventory_system'
        )
        cursor = connection.cursor()
        return connection, cursor
    except Exception as e:
        messagebox.showerror('Error', f'Database connection error: {e}')
        return None, None
    cursor.execute('CREATE DATABASE IF NOT EXISTS inventory_system')
    cursor.execute('USE inventory_system')
    cursor.execute('CREATE TABLE IF NOT EXISTS employee_data(empid INT PRIMARY KEY,name VARCHAR(100),email VARCHAR(100),'
                   'gender VARCHAR(50),dob VARCHAR(30),'
                   'contact VARCHAR(30),employment_type VARCHAR(50),work_shift VARCHAR(50),address VARCHAR(50),'
                   'salary VARCHAR(50),user_type VARCHAR(50),supplier VARCHAR(60),doj VARCHAR(70),education VARCHAR(80),category VARCHAR(100),password VARCHAR(50))')

connect_database()
def employee_form(window):
    global back_image
    employee_frame=Frame(window,width=1070,height=567)
    employee_frame.place(x=200,y=100)

    heading_Label=(
        Label(employee_frame,
              text='Manage Employee Details',
              font=('times new roman',16,'bold')
                       ,bg='#0f4d7d',fg='white'))
    heading_Label.place(x=0,y=0,relwidth=1)
    back_image = PhotoImage(file='back.png')
    back_button=Button(employee_frame,image=back_image,bd=0,cursor='hand2',command=lambda:employee_frame.place_forget())

    back_button.place(x=10,y=30)

    top_frame=Frame(employee_frame,bg='white')
    top_frame.place(x=0,y=60,relwidth=1,height=235)
    search_frame=Frame(top_frame)
    search_frame.pack()
    search_combobox=ttk.Combobox(search_frame,values=('Id','Name','Email'),font=('times new roman',12),state='readonly',justify='center')
    search_combobox.set('Search By')
    search_combobox.grid(row=0,column=0,padx=20)
    search_entry=Entry(search_frame,font=('times new roman',12,'bold'),bg='light yellow')
    search_entry.grid(row=0,column=1)
    search_button=Button(search_frame,text='Search',font=('times new roman',12,'bold'),width=10,cursor='hand2',fg='white',bg='#0f4d7d')
    search_button.grid(row=0,column=2,padx=20)
    show_button = Button(search_frame, text='Show All', font=('times new roman', 12, 'bold'),width=10,cursor='hand2',fg='white',bg='#0f4d7d')
    show_button.grid(row=0, column=3,)
    horizontal_scrollbar=Scrollbar(top_frame,orient=HORIZONTAL)
    vertical_scrollbar=Scrollbar(top_frame,orient=VERTICAL)

    employee_treeview=ttk.Treeview(top_frame,columns=('empid','name','email','gender','dob','contact','employment_type','education','work_shift',
                                                      'address','doj','salary','usertype'),show='headings',
                                   yscrollcommand=vertical_scrollbar.set,xscrollcommand=horizontal_scrollbar.set)
    horizontal_scrollbar.pack(side=BOTTOM,fill=X)
    vertical_scrollbar.pack(side=RIGHT,fill=Y,pady=(10,0))
    horizontal_scrollbar.config(command=employee_treeview.xview)
    vertical_scrollbar.config(command=employee_treeview.yview)
    employee_treeview.pack(pady=(10,0))

    employee_treeview.heading('empid',text='Employee ID')
    employee_treeview.heading('name',text='Employee Name')
    employee_treeview.heading('email',text='Employee Email')
    employee_treeview.heading('gender',text='Gender')
    employee_treeview.heading('dob',text='Date of Birth')
    employee_treeview.heading('contact',text='Contact Number')
    employee_treeview.heading('employment_type',text='Employment Type')
    employee_treeview.heading('education',text='Education')
    employee_treeview.heading('work_shift',text='Work Shift')
    employee_treeview.heading('address',text='Address')
    employee_treeview.heading('doj',text='DOJ')
    employee_treeview.heading('salary',text='Salary')
    employee_treeview.heading('usertype',text='User Type')

    employee_treeview.column('empid',width=60)
    employee_treeview.column('name',width=148)
    employee_treeview.column('email',width=60)
    employee_treeview.column('gender',width=80)
    employee_treeview.column('dob',width=100)
    employee_treeview.column('contact',width=100)
    employee_treeview.column('employment_type',width=120)
    employee_treeview.column('education',width=120)
    employee_treeview.column('work_shift',width=120)
    employee_treeview.column('address',width=200)
    employee_treeview.column('doj',width=100)
    employee_treeview.column('salary',width=140)
    employee_treeview.column('usertype',width=120)

    detail_frame=Frame(employee_frame)
    detail_frame.place(x=0,y=300)

    empid_label=Label(detail_frame,text='Emp ID',font=('times new roman',12,))
    empid_label.grid(row=0,column=0,padx=20)
    empid_entry=Entry(detail_frame,font=('times new roman',12,),bg='light yellow')
    empid_entry.grid(row=0,column=1,padx=20)

    name_label = Label(detail_frame, text='Name', font=('times new roman', 12,))
    name_label.grid(row=0, column=2, padx=20)
    name_entry = Entry(detail_frame, font=('times new roman', 12,), bg='light yellow')
    name_entry.grid(row=0, column=3, padx=20)

    email_label = Label(detail_frame, text='Email', font=('times new roman', 12,))
    email_label.grid(row=0, column=4, padx=20)
    email_entry = Entry(detail_frame, font=('times new roman', 12,), bg='light yellow')
    email_entry.grid(row=0, column=5, padx=20,pady=10)

    gender_label = Label(detail_frame, text='Gender', font=('times new roman', 12,))
    gender_label.grid(row=1, column=0, padx=20,pady=10)

    gender_combobox=ttk.Combobox(detail_frame,values=('Male','Female','Other'),font=('times new roman',12,),width=18,state='readonly')
    gender_combobox.set('Select gender')
    gender_combobox.grid(row=1, column=1)

    dob_label = Label(detail_frame, text='Date Of Birth', font=('times new roman', 12,))
    dob_label.grid(row=1, column=2, padx=20, pady=10)

    dob_date_entry=DateEntry(detail_frame,width=18, font=('times new roman', 12,),state='readonly',date_pattern='dd/mm/yyyy')
    dob_date_entry.grid(row=1, column=3)

    contact_label = Label(detail_frame, text='Contact', font=('times new roman', 12,))
    contact_label.grid(row=1, column=4, padx=20)
    contact_entry = Entry(detail_frame, font=('times new roman', 12,), bg='light yellow')
    contact_entry.grid(row=1, column=5, padx=20, pady=10)

    employment_type_label = Label(detail_frame, text='Employment Type', font=('times new roman', 12,))
    employment_type_label.grid(row=2, column=0, padx=20, pady=10)

    employment_type_combobox = ttk.Combobox(detail_frame, values=('Full Time','Part Time','Casual','Contract','Intern'), font=('times new roman', 12,),
                                   width=18, state='readonly')
    employment_type_combobox.set('Select Type')
    employment_type_combobox.grid(row=2, column=1)

    education_label = Label(detail_frame, text='Education', font=('times new roman', 12,))
    education_label.grid(row=2, column=2, padx=20, pady=10)

    education_combobox = ttk.Combobox(detail_frame, values=('10+2','Diploma', 'Btech', 'BBA'), font=('times new roman', 12,),
                                   width=18, state='readonly')
    education_combobox.set('Select education')
    education_combobox.grid(row=2, column=3)

    work_shift_label = Label(detail_frame, text='Work Shift', font=('times new roman', 12,))
    work_shift_label.grid(row=2, column=4, padx=20, pady=10)

    work_shift_combobox = ttk.Combobox(detail_frame, values=('Night', 'Evening', 'Morning'), font=('times new roman', 12,),
                                   width=18, state='readonly')
    work_shift_combobox.set('Select shift')
    work_shift_combobox.grid(row=2, column=5)

    address_label = Label(detail_frame, text='Address', font=('times new roman', 12,))
    address_label.grid(row=3, column=0, padx=20, pady=10,sticky='w')
    address_text=Text(detail_frame,width=20,height=3, font=('times new roman', 12,),bg='light yellow')
    address_text.grid(row=3, column=1)

    doj_label = Label(detail_frame, text='Date Of Joining', font=('times new roman', 12,))
    doj_label.grid(row=3, column=2, padx=20, pady=10)

    doj_date_entry = DateEntry(detail_frame, width=18, font=('times new roman', 12,), state='readonly',
                               date_pattern='dd/mm/yyyy')
    doj_date_entry.grid(row=3, column=3)
    salary_label = Label(detail_frame, text='Salary', font=('times new roman', 12,))
    salary_label.grid(row=3, column=4, padx=20)
    salary_entry = Entry(detail_frame, font=('times new roman', 12,), bg='light yellow')
    salary_entry.grid(row=3, column=5, padx=20, pady=10)

    user_type_label = Label(detail_frame, text='User Type', font=('times new roman', 12,))
    user_type_label.grid(row=4, column=2, padx=20, pady=10)

    user_type_combobox = ttk.Combobox(detail_frame,
                                            values=('Admin', 'Employee'),
                                            font=('times new roman', 12,),
                                            width=18, state='readonly')
    user_type_combobox.set('Select User Type')
    user_type_combobox.grid(row=4, column=3)

    password_label = Label(detail_frame, text='Password', font=('times new roman', 12,))
    password_label.grid(row=4, column=4, padx=20)
    password_entry = Entry(detail_frame, font=('times new roman', 12,), bg='light yellow')
    password_entry.grid(row=4, column=5, padx=20, pady=10)

    button_frame=Frame(employee_frame)
    button_frame.place(x=230,y=540)

    add_button=Button(button_frame,text='Add',font=('times new roman',12),width=10,cursor='hand2',fg='white',bg='#0f4d7d')
    add_button.grid(row=0,column=0,padx=20)

    update_button = Button(button_frame, text='Update', font=('times new roman', 12), width=10, cursor='hand2', fg='white',
                        bg='#0f4d7d')
    update_button.grid(row=0, column=1, padx=20)

    delete_button = Button(button_frame, text='Delete', font=('times new roman', 12), width=10, cursor='hand2', fg='white',
                        bg='#0f4d7d')
    delete_button.grid(row=0, column=2, padx=20)

    clear_button = Button(button_frame, text='Clear', font=('times new roman', 12), width=10, cursor='hand2', fg='white',
                        bg='#0f4d7d')
    clear_button.grid(row=0, column=3, padx=20)