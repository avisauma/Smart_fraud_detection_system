from .database import init_db,connect
init_db()
with connect() as c:
    cur=c.execute("INSERT INTO actions(investigation_id,action_type,approval_status) VALUES(?,?,?)",(1,'freeze_transaction','PENDING_APPROVAL'))
    print('Created demo action ID:',cur.lastrowid)
