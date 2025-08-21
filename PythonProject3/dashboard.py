from tkinter import *

from employee import employee_form



window = Tk()
window.title('Dashboard')
window.geometry('1270x708+0+0')
window.resizable(0, 0)
window.configure(bg='white')

bg_image = PhotoImage(file='supply-chain-management.png')
titlelabel = Label(window, image=bg_image,compound=RIGHT,text='Inventory Management System', font=('times new roman',40,'bold'),bg='#010c48',fg='white',anchor='w',padx=20)
titlelabel.place(x=0, y=0, relwidth=1)

logoutButton = Button(window, text='Logout',font=('times new roman',20,'bold'), command=window.destroy)
logoutButton.place(x=1120, y=10)

subtitleLabel=Label(window,text='Welcome Admin\t\t Date:20-08-2025\t\t Time:11:31:28 pm',font=('times new roman',15),bg='#4d636d',fg='white',anchor='w',padx=20)

subtitleLabel.place(x=0, y=70,relwidth=1)

leftFrame = Frame(window)
leftFrame.place(x=0, y=102,width=250,height=1855)
logoImage=PhotoImage(file='logo.png')
imageLabel=Label(leftFrame,image=logoImage)
imageLabel.pack()

menuLabel=Label(leftFrame,text='Menu',font=('times new roman',20),bg='#4d636d',fg='white',anchor='w',padx=60)
menuLabel.pack(fill=X)

employee_icon=PhotoImage(file='employee.png')
employee_button=Button(leftFrame,image=employee_icon,compound=LEFT,text='Employee',font=('times new roman',20,'bold'),anchor='w',command=lambda :employee_form(window))
employee_button.pack(fill=X)

supplier_icon=PhotoImage(file='supplier.png')
supplier_button=Button(leftFrame,image=supplier_icon,compound=LEFT,text='Supplier',font=('times new roman',20,'bold'),anchor='w')
supplier_button.pack(fill=X)

category_icon=PhotoImage(file='category.png')
category_button=Button(leftFrame,image=category_icon,compound=LEFT,text='Category',font=('times new roman',20,'bold'),anchor='w')
category_button.pack(fill=X)

product_icon=PhotoImage(file='product.png')
product_button=Button(leftFrame,image=product_icon,compound=LEFT,text='Product',font=('times new roman',20,'bold'),anchor='w')
product_button.pack(fill=X)

sales_icon=PhotoImage(file='sales.png')
sales_button=Button(leftFrame,image=sales_icon,compound=LEFT,text='Sales',font=('times new roman',20,'bold'),anchor='w')
sales_button.pack(fill=X)

exit_icon=PhotoImage(file='exit.png')
exit_button=Button(leftFrame,image=exit_icon,compound=LEFT,text='Exit',font=('times new roman',20,'bold'),anchor='w')
exit_button.pack(fill=X)


emp_frame=Frame(window,bg='#2C3E50',bd=3,relief=RIDGE)
emp_frame.place(x=400,y=125,width=200,height=100)
total_emp_icon=PhotoImage(file='total employees.png')
total_emp_icon_label=Label(emp_frame,image=total_emp_icon,bg='#2C3E50')
total_emp_icon_label.pack()

total_emp_label=Label(emp_frame,text='Total Employee',bg='#2C3E50',fg='white',font=('times new roman',15,'bold'))
total_emp_label.pack()

total_emp_count_label=Label(emp_frame,text='0',bg='#2C3E50',fg='white',font=('times new roman',15,'bold'))
total_emp_count_label.pack()

cat_frame=Frame(window,bg='#8E44AD',bd=3,relief=RIDGE)
cat_frame.place(x=800,y=125,width=200,height=100)
total_cat_icon=PhotoImage(file='total category.png')
total_cat_icon_label=Label(cat_frame,image=total_cat_icon,bg='#8E44AD')
total_cat_icon_label.pack()

total_cat_label=Label(cat_frame,text='Total category',bg='#8E44AD',fg='white',font=('times new roman',15,'bold'))
total_cat_label.pack()

total_cat_count_label=Label(cat_frame,text='0',bg='#8E44AD',fg='white',font=('times new roman',15,'bold'))
total_cat_count_label.pack()

sup_frame=Frame(window,bg='#E74C3C',bd=3,relief=RIDGE)
sup_frame.place(x=400,y=295,width=200,height=100)
total_sup_icon=PhotoImage(file='total sup.png')
total_sup_icon_label=Label(sup_frame,image=total_sup_icon,bg='#E74C3C')
total_sup_icon_label.pack()

total_sup_label=Label(sup_frame,text='Total Suppliers',bg='#E74C3C',fg='white',font=('times new roman',15,'bold'))
total_sup_label.pack()

total_sup_count_label=Label(sup_frame,text='0',bg='#E74C3C',fg='white',font=('times new roman',15,'bold'))
total_sup_count_label.pack()

sal_frame=Frame(window,bg='#2C3E50',bd=3,relief=RIDGE)
sal_frame.place(x=800,y=290,width=200,height=100)
total_sal_icon=PhotoImage(file='total sales.png')
total_sal_icon_label=Label(sal_frame,image=total_sal_icon,bg='#2C3E50')
total_sal_icon_label.pack()

total_sal_label=Label(sal_frame,text='Total Sales',bg='#2C3E50',fg='white',font=('times new roman',15,'bold'))
total_sal_label.pack()

total_sal_count_label=Label(sal_frame,text='0',bg='#2C3E50',fg='white',font=('times new roman',15,'bold'))
total_sal_count_label.pack()

pod_frame=Frame(window,bg='#27AE60',bd=3,relief=RIDGE)
pod_frame.place(x=600,y=495,width=200,height=100)
total_pod_icon=PhotoImage(file='total product.png')
total_pod_icon_label=Label(pod_frame,image=total_pod_icon,bg='#27AE60')
total_pod_icon_label.pack()

total_pod_label=Label(pod_frame,text='Total Product',bg='#27AE60',fg='white',font=('times new roman',15,'bold'))
total_pod_label.pack()

total_pod_count_label=Label(pod_frame,text='0',bg='#27AE60',fg='white',font=('times new roman',15,'bold'))
total_pod_count_label.pack()






window.mainloop()

