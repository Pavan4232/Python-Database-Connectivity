from db_c import curobj
def login_fea():
    a_e=input("enter admin email:")
    a_p=input("enter admin password:")
    query="select * from admin where admin_id=%s"
    curobj.execute(query,(1,))
    data=curobj.fetchone()
    if a_e==data[2] and a_p==data[3]:
        return True
login_fea()