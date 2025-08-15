

import csv
import io
import os

def generate_sql_from_csv(csv_path, sql_path, schema_name=None):
    try:
        with open(csv_path, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file)
            header = next(csv_reader)
            
            # Quote column names to handle spaces and special characters
            quoted_header = [f'"{h}"' for h in header]
            base_table_name = os.path.splitext(os.path.basename(csv_path))[0]
            table_name = f"{schema_name}.{base_table_name}" if schema_name else base_table_name

            # NOTE: Column types are hardcoded for the 'analysis.csv' file.
            create_table_statement = f'''CREATE TABLE IF NOT EXISTS {table_name} (
    "acceptance" VARCHAR(255),
    "processus" VARCHAR(255),
    "origine" VARCHAR(255),
    "famile" VARCHAR(255),
    "categorie" VARCHAR(255),
    "BILLING CYCLE DATE" DATE,
    "bank" VARCHAR(255),
    "TOTAL CHARGE" DECIMAL(12, 2),
    "id" INTEGER PRIMARY KEY
);
'''
            with open(sql_path, 'w', encoding='utf-8') as sql_file:
                sql_file.write(create_table_statement + "\n")
                
                insert_prefix = f'INSERT INTO {table_name} ({", ".join(quoted_header)}) VALUES\n'
                
                values_list = []
                for row in csv_reader:
                    values = []
                    for i, value in enumerate(row):
                        if value == 'NULL' or value == '':
                            values.append('NULL')
                        # TOTAL CHARGE (index 7) and id (index 8) are numeric
                        elif i == 7: # DECIMAL for "TOTAL CHARGE"
                            cleaned_value = value.replace(',', '.').strip()
                            try:
                                float(cleaned_value) # check if it's a number
                                values.append(cleaned_value)
                            except ValueError:
                                values.append('NULL') # If not a number, insert NULL
                        elif i == 8: # INTEGER for "id"
                            cleaned_value = value.strip()
                            try:
                                int(cleaned_value) # check if it's an integer
                                values.append(cleaned_value)
                            except ValueError:
                                values.append('NULL') # If not a number, insert NULL
                        else:
                            # Escape single quotes for SQL
                            escaped_value = value.replace("'", "''")
                            values.append(f"'{escaped_value}'")
                    
                    values_list.append(f"({', '.join(values)})")

                insert_suffix = ' ON CONFLICT ("id") DO NOTHING'
                # Batch inserts in groups of 1000 for better performance
                for i in range(0, len(values_list), 1000):
                    batch = values_list[i:i+1000]
                    sql_file.write(f"{insert_prefix}{', \n'.join(batch)}{insert_suffix};\n\n")
        print(f"Successfully generated {sql_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    schema = 'target2'
    csv_file = 'analysis.csv'
    sql_file_name = os.path.splitext(os.path.basename(csv_file))[0] + '.sql'

    output_dir = os.path.join('docker-compose', 'changelog', 'changes', 'sql')
    os.makedirs(output_dir, exist_ok=True)
    sql_path = os.path.join(output_dir, sql_file_name)

    generate_sql_from_csv(csv_file, sql_path, schema_name=schema)
