from sqlalchemy import create_engine, MetaData, Integer, Float, String, text, Date, Table, Column
from sqlalchemy import create_engine
import csv
from datetime import datetime

engine = create_engine('sqlite:///database.db')

meta = MetaData()

stations = Table(
    "stations", meta,
    Column("id", Integer, primary_key=True, autoincrement=True), 
    Column("station", String),
    Column("latitude", Float),
    Column("longitude", Float),
    Column("elevation", Float),
    Column("name", String),
    Column("country", String),
    Column("state", String),
)

measurements = Table(
    "measurements", meta,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("station", String),
    Column("date", Date),
    Column("precip", Float),
    Column("tobs", Float),
)

meta.create_all(engine)

with engine.begin() as conn:

    with open(r"C:\Users\ayuru\Desktop\Py\alchemy\clean_stations.csv") as f:
        reader = csv.DictReader(f)

        for row in reader:
            conn.execute(
                stations.insert().values(
                    station=row["station"],
                    latitude=float(row["latitude"]),
                    longitude=float(row["longitude"]),
                    elevation=float(row["elevation"]),
                    name=row["name"],
                    country=row["country"],
                    state=row["state"]
                )
            )

    with open(r"C:\Users\ayuru\Desktop\Py\alchemy\clean_measure.csv") as f:
        reader = csv.DictReader(f)

        for row in reader:
            date = datetime.strptime(
                row["date"],
                "%Y-%m-%d"
            ).date()

            conn.execute(
                measurements.insert().values(
                    station=row["station"],
                    date=date,
                    precip=float(row["precip"]),
                    tobs=float(row["tobs"])
                )
            )


def get_first_stations(conn):
    result = conn.execute(
        text("SELECT * FROM stations LIMIT 5")
    )
    return result.fetchall()

with engine.begin() as conn:
    stations_data = get_first_stations(conn)
    print(stations_data)