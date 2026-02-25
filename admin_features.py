from db_c import curobj,conn
def create_trainer(t_n,t_e,t_ph,a_id):
    query="insert into trainers(t_name,t_email,t_ph,admin_id) values(%s,%s,%s,%s)"
    curobj.execute(query,(t_n,t_e,t_ph,a_id))
    conn.commit()
    print("trainer added succesfully")
    

def create_batches(b_name,a_id,t_id):
    query="insert into batches(b_name,admin_id,trainer_id) values (%s,%s,%s)"
    curobj.execute(query,(b_name,a_id,t_id))
    conn.commit
    print("batches added succesfully")


def create_students(a,b,c,d,e,f):
    query="insert into student(s_name,s_email,s_no,s_t_id,s_b_id,s_a_id) values (%s,%s,%s,%s,%s,%s)"
    curobj.execute(query,(a,b,c,d,e,f))
    conn.commit
    print("student added succesfully")


def fetch_all_trainers():
    query="select * from trainers"
    curobj.execute(query)
    data=curobj.fetchone()
    print(data)


    print("trainers fetched succesfully")



def fetch_all_batches():
    query="select * from batches"
    curobj.execute(query)
    data=curobj.fetchone()
    print(data)


    print("batches fetched succesfully")



def fetch_all_students():
    query="select * from student"
    curobj.execute(query)
    data=curobj.fetchone()
    print(data)

    print("students fetched succesfully")


def fetch_t_b_data(t_id):
    query = """
            select t_id, t_name, b_id, b_name 
            from trainers 
            inner join batches 
            on trainers.t_id = batches.trainer_id
            where trainers.t_id = %s
    """
    curobj.execute(query, (t_id,))
    data = curobj.fetchall()
    print(data)
    print("trainers + their batch data fetched successfully")


def fetch_t_s_data(t_id):
    query = """
            select t_id, t_name,s_name,s_email,s_b_id
            from trainers 
            inner join student
            on trainers.t_id = student.s_t_id
            where trainers.t_id = %s
    """
    curobj.execute(query, (t_id,))
    data = curobj.fetchall()
    print(data)
    print("trainers + their batch data fetched successfully")

