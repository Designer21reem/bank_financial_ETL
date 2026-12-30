import os

import pandas as pd
import pyodbc
from dotenv import load_dotenv

load_dotenv()

SQL_SERVER = os.getenv("SQL_SERVER", r"localhost\SQLEXPRESS01")
SQL_DATABASE = os.getenv("SQL_DATABASE", "Bank")
SQL_DRIVER = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")



DATA_FILES ={
    "client":{
        "file_path": "data/raw/client.csv",
        "table_name" : "bronze.client",
    },
    "account":{
        "file_path": "data/raw/account.csv",
        "table_name": "bronze.account",
        "rename": {"date": "account_date"},
    },
    "card":{
        "file_path": "data/raw/card.csv",
        "table_name": "bronze.card",
        "rename": {"type": "type_card"},
    },
    "disp":{
        "file_path": "data/raw/disp.csv",
        "table_name": "bronze.disp",
        "rename": {"type": "type_disp"},
    },
    "district":{
        "file_path": "data/raw/district.csv",
        "table_name": "bronze.district",
    },
    "loan":{
        "file_path": "data/raw/loan.csv",
        "table_name": "bronze.loan",
        "rename": {"date": "date_loan"},
    },
    "order":{
        "file_path": "data/raw/order.csv",
        "table_name": "bronze.orders",
    },
    "trans":{
        "file_path": "data/raw/trans.csv",
        "table_name": "bronze.trans",
        "rename": {"date": "date_trans", "type": "type_trans"},
    },

}

def get_connection():
    connection_string = (
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DATABASE};"
        f"DRIVER={SQL_DRIVER};"
        "trusted_connection=yes;"
    )
    return pyodbc.connect(connection_string)


def load_csv_to_bronze(file_path, table_name, rename=None):
    print(f"loading {file_path} to {table_name}")

    df = pd.read_csv(file_path,sep=";",dtype=str)

    if rename:
        df = df.rename(columns=rename)


    df = df.astype(object).where(pd.notnull(df), None)

    columns = list(df.columns) #نحول لاعمدة الى قائمة ["client_id", "birth_number", "district_id"]
    column_list = ",".join(columns) #join بتلزق عناصر القائمة بنص واحد وبتحط , بينهم: "client_id,birth_number,district_id"
    placeholders = ",".join(["?"] * len(columns)) #len(columns) عدد الأعمدة: 3
                                                    #["?"] * 3 بتكرر: ["?", "?", "?"]
                                                    #join بتلزقهم: "?,?,?"


    insert_sql = f"""
             insert into {table_name} ({column_list})
             values({placeholders})
             """
    rows = df.values.tolist() #بتحوّل الجدول لقائمة، وكل صف جوّاها قائمة:
                              #[["1", "706213", "18"],
                              # ["2", "450204", "1"]]
 #print(df.head()): أول 5 صفوف من الجدول#


    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.fast_executemany = True  # يدز بيانات بشكل دفعات
        cursor.execute(f"truncate table {table_name}")
        cursor.executemany(insert_sql, rows) #نفّذ جملة insert لكل صف في rows
        conn.commit()

    print(f"loaded {len(rows)} rows from {file_path} to {table_name}")


def main():
    for source_name, config in DATA_FILES.items():
        load_csv_to_bronze(
            file_path=config["file_path"],
            table_name=config["table_name"],
            rename=config.get("rename")
            #استخدمنا .get("rename") لأن بعض الملفات، مثل client، ما إلها rename. فبترجع None بدل ما يوقف الكود بخطأ.

        )

if __name__ == "__main__":
    main()

