from tkinter import ttk
import tkinter as tk
import mysql.connector as mysql
import re
from tkinter import messagebox


try :
    db = mysql.connect(
        user="root",
        password="Root@1234",
        host="localhost",
        port =3306,
        database = "User_table"
    )
    if db.is_connected:
        print("successful")
except Exception as e:
    print(e)
mycursur = db.cursor()
# sql = """Create table UserData (
#     name varchar(50),
#     email varchar(50),
#     password varchar(50)
# )"""



def login_screen():
    for widget in root.winfo_children():
        widget.destroy()
    def Login():
        # email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        
        email =email_login_input.get()
        
        pass_word = pass_word_login_input.get()
        
        if email == ""  and pass_word == "":
            messagebox.showwarning("Warning", "Please enter your full Details.")
        elif email == "" :
            messagebox.showwarning("Warning", "Please enter your Email.")
        
       
        # elif not email:  # Check if email is empty.
        #     messagebox.showwarning("Warning", "Please enter your Email.") 
        # elif not re.match(email_pattern, email):  # Validate email format.
        #    messagebox.showwarning("Warning", "Please enter a valid Email.") 

        elif pass_word == "":
            messagebox.showwarning("Warning", "Please enter your Password.")
        

        else:
            query = "SELECT * FROM UserData WHERE email=%s AND password=%s"
            mycursur.execute(query, (email, pass_word))
            user = mycursur.fetchone()
            if user:
                result = messagebox.askyesno("Confirm Login", "Are you sure you want to Login?")
                if result:
                    messagebox.showinfo("Success", "Login successful!")
                else:
                    messagebox.showinfo("Cancelled", "Login cancelled")
            else:
                messagebox.showerror("Error", "User doesn't exist or incorrect password.")


    label = ttk.Label(text = "Login" ,font=("Arial"
 ,16, "bold"))
    label.grid(row = 0,column=1,columnspan=1,pady=10 )


    email = ttk.Label(root,text="Email",font=("Arial",12))
    email_login_input = ttk.Entry(root,text="Enter your Email")
    email.grid(row=2,column=0,sticky="e",padx=5,pady=5)
    email_login_input.grid(row=2,column=1,sticky="ew",padx=5,pady=5)




    pass_word = ttk.Label(root,text="Password",font=("Arial",12))
    pass_word_login_input = ttk.Entry(root,text="Enter your Password")
    pass_word.grid(row=3,column=0,sticky="e",padx=5,pady=5)
    pass_word_login_input.grid(row=3,column=1,sticky="ew",padx=5,pady=5)



    singUp_btn = ttk.Button(text = "Login",command=Login)
    singUp_btn.grid(row=5,column=1,pady=5)

    already_label = ttk.Label(text="Don't have an account?")
    already_label.grid(row=6,column=1,sticky='ew',pady=5)

    login_btn = ttk.Button(text="Sign up" , command=singUp_screen)
    login_btn.grid(row=7,column=1, sticky='ew')




# # sing up screen


def singUp_screen():
    for widget in root.winfo_children():
        widget.destroy()

    def Signup():
        
        name =full_name_input.get()
        email =email_input.get()
        
        pass_word = pass_word_input.get()
        confirm_pass = confirm_input.get()
        if name == "" and email == ""  and pass_word == "" and confirm_pass=="":
            messagebox.showwarning("Warning", "Please enter your full Details.")
        elif name == "":
            messagebox.showwarning("Warning", "Please enter your full Name.")
        elif email == "" :
            messagebox.showwarning("Warning", "Please enter your Email.")
        elif pass_word == "":
            messagebox.showwarning("Warning", "Please enter your Password.")
        elif confirm_pass == "":
            messagebox.showwarning("Warning", "Please Re-Enter your Password.")
        elif pass_word != confirm_pass:
            messagebox.showwarning("Warning", "Please match your password.")

        else :
            result = messagebox.askyesno("Confirm Signup", "Are you sure you want to create an account with these details?")
            if result:
                sql = """
                insert into UserData(name,email,password ) values(%s,%s,%s)
                """
                val = (name,email,pass_word)
                mycursur.execute(sql,val)
                messagebox.showinfo("Success","Account created successfully!")
            else:
                messagebox.showinfo("Cancelled","Signup cancelled")





        
       

    label = ttk.Label(text = "Sign Up" ,font=("Arial"
 ,16, "bold"))
    label.grid(row = 0,column=1,columnspan=1,pady=10 )
    full_name = ttk.Label(root,text="Name",font=("Arial",12))
    full_name_input = ttk.Entry(root,text="Enter your full name")
    full_name.grid(row=1, column=0, sticky="e", padx=5,pady=5) # Align label to the right
    full_name_input.grid(row=1, column=1, sticky="ew", padx=5,pady=5) 

    email = ttk.Label(root,text="Email",font=("Arial",12))
    email_input = ttk.Entry(root,text="Enter your Email")
    email.grid(row=2,column=0,sticky="e",padx=5,pady=5)
    email_input.grid(row=2,column=1,sticky="ew",padx=5,pady=5)




    pass_word = ttk.Label(root,text="Password",font=("Arial",12))
    pass_word_input = ttk.Entry(root,text="Enter your Password",show="*")
    pass_word.grid(row=3,column=0,sticky="e",padx=5,pady=5)
    pass_word_input.grid(row=3,column=1,sticky="ew",padx=5,pady=5)



    confirm = ttk.Label(root,text="Confirm",font=("Arial",12))
    confirm_input = ttk.Entry(root,text="Re-Enter your Password",show="*")
    confirm.grid(row=4,column=0,sticky="e",padx=5,pady=5)
    confirm_input.grid(row=4,column=1,sticky="ew",padx=5,pady=5)


    singUp_btn = ttk.Button(text = "Sing Up",command=Signup)
    singUp_btn.grid(row=5,column=1,pady=5)

    already_label = ttk.Label(text="Already have an account?")
    already_label.grid(row=6,column=1,sticky='ew',pady=5)

    login_btn = ttk.Button(text="Login", command=login_screen)
    login_btn.grid(row=7,column=1, sticky='ew')
root = tk.Tk()
root.title("User Page")
root.geometry("400x300")

    
root.grid_rowconfigure(9, weight=1)
root.grid_rowconfigure(0, weight=1) # Add a row below the button for vertical centering
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(2, weight=1) #
if singUp_screen():
    singUp_screen()
root.mainloop()
# db.commit()
for i in mycursur:
    print(i)
mycursur.close()
db.close()
