# pip install sqlalchemy
# sqlalchemy : python 에서 RDBS 연결하는 패키지

# pip install pymysql

from sqlalchemy import create_engine, text

user_id = "dev"
password = "dev1234"
host = "localhost:3307/ex260310"
db_info = f"mysql+pymysql://{user_id}:{password}@{host}"

engine = create_engine(db_info, connect_args={})
conn = engine.connect()
# conn.execute(sql구문)

conn.execute("select * from posts") # 오류
rows = conn.execute(text("select * from posts"))
rows.fetchall()

import pandas as pd
df = pd.read_sql(text("select * from posts"), conn)
df["created_at"] = df["created_at"].astype(str)
df["updated_at"] = df["updated_at"].astype(str)

df.to_dict(orient="records")
# DB는 동시에 사용할 수 있는 연결 수가 제한되어 있어서
# 사용하고 나면 연결을 끊어 줘야됨
conn.close()

# with 구문 내에서만 conn 동작하고 자연스럽게 닫힘
df = None
# conn = engine.connect()
with engine.connect() as conn :
    df = pd.read_sql(text("select * from posts"), conn)
    df["created_at"] = df["created_at"].astype(str)
    df["updated_at"] = df["updated_at"].astype(str)

    df.to_dict(orient="records")    

# Java에 traditional 같은 역할
# with engine.begin() as conn:
    # sql query1
    # sql query2 오류 발생시
    # sql query3
    # 오류 발생시 SQL query 1, 2, 3 모두를 취소(롤백)
    
with engine.connect() as conn :
    # sql 인젝션 : 의도적으로 sql 구문을 수정해서 데이터를 탈취하는 해킹 기법
   
    # f"select * from posts where posts_id = {num}"
    # where 1=1 & 다른 데이터 추출 SQL 추가로 기재
    # 데이터 탈취하는 형태
    
    # 오답
    num = 3
    df = pd.read_sql(text(f"select * from posts where post_id = {num}"), conn)

    # SQL 인젝션이 방지
with engine.connect() as conn :    
    num = 1
    df = pd.read_sql(text(f"select * from posts where post_id = :num"), conn, params={"num":num})
    
with engine.connect() as conn :
    row = conn.execute(text("select * from posts where post_id = :num"), {"num":num})

row.fetchall()
