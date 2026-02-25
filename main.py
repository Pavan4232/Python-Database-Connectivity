from admin_features import create_trainer,create_batches,create_students,fetch_all_trainers,fetch_all_batches,fetch_all_students,fetch_t_b_data,fetch_t_s_data
from admin_login_fea import login_fea
admin_log_status=login_fea()
print(admin_log_status,5)

if admin_log_status:
    print("super admin added successfully")
    while True:
        print("""
            1.create trainers
            2.create batches
            3.create students
            4.fetch all trainers
            5.fetch all batches
            6.fetch all students
            7.fetch trainers + their batches data only
            8.fetch trainers + their students data only
        """)

        i=int(input("enter your choice:"))
        if i==1:
            t_n=input("enter trainer name here:")
            t_e=input("enter trainer e mail here :")
            t_ph=input("enter trainer phone num:")
            a_id=int(input("enter admin id here:"))
            create_trainer(t_n,t_e,t_ph,a_id)

        elif i==2:
            b_name=input("enter batch name:")
            a_id=int(input("enter admin id:"))
            t_id=int(input("eter trainer id"))
            create_batches(b_name,a_id,t_id)


        elif i==3:
            s_name=input("enter student name:")
            s_email=input("enter email here:")
            t_ph=int(input("eter phone here:"))
            s_t_id=int(input("enter s_traier_id here:"))
            s_b_id=int(input("enter s_batch_id here:"))
            s_a_id=int(input("enter s_admin_id here:"))
            create_students(s_name,s_email,t_ph,s_t_id,s_b_id,s_a_id)

        elif i==4:
            fetch_all_trainers()

        elif i==5:
            fetch_all_batches()
        
        elif i==6:
            fetch_all_students()
            
        elif i==7:
            t_id=int(input("enter tranier id to get his all his batches " \
            "data:"))
            fetch_t_b_data(t_id)

        elif i==8:
            t_id=int(input("enter trainer id to get his all students"))
            fetch_t_s_data(t_id)
