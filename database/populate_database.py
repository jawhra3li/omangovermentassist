from init_db import create_tables, seed_sample_data

create_tables()
seed_sample_data(force=True)

print("All database records inserted successfully.")
