
import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass

# Load cleaned dataset
df = pd.read_csv("data/amazon_sales_cleaned.csv")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Enter MySQL password
password = getpass("Enter MySQL root password: ")

# Connect to MySQL
connection_url = URL.create(
    drivername="mysql+mysqlconnector",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="amazon_sales_db"
)

engine = create_engine(connection_url)

# Import data into MySQL
df.to_sql(
    name="sales",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Dataset imported successfully!")
print("Total rows imported:", len(df))

engine.dispose()
