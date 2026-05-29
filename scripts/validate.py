import pandera as pa
from pandera import Column, Check

schema = pa.DataFrameSchema({
    "patient_id": Column(int),
    "hospital": Column(str),
    "department": Column(str),
    "visit_date": Column(pa.DateTime),
    "wait_time_minutes": Column(int, Check.ge(0)),
    "priority_level": Column(str),
    "status": Column(str)
})

def validate_data(df):
    df = schema.validate(df)
    print("Validation successful")
    return df
