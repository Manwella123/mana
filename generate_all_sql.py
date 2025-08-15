
import csv
import io
import os
import glob

def generate_sql_from_csv(csv_path, sql_path, schema_name=None):
    try:
        with open(csv_path, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file)
            header = next(csv_reader)
            
            # Quote column names to handle spaces and special characters
            quoted_header = [f'"{h}"' for h in header]
            base_table_name = os.path.splitext(os.path.basename(csv_path))[0]
            table_name = f"{schema_name}.{base_table_name}" if schema_name else base_table_name

            # Define column types based on header names
            column_types = []
            for h in header:
                if h.lower() in ['id', 'invoiceid']:
                    column_types.append('INTEGER')
                elif 'date' in h.lower():
                    column_types.append('DATE')
                elif 'charge' in h.lower() or 'amount' in h.lower():
                    column_types.append('DECIMAL(12, 2)')
                else:
                    column_types.append('VARCHAR(255)')

            create_table_statement = f"CREATE TABLE IF NOT EXISTS {table_name} (\n"
            for i, h in enumerate(quoted_header):
                create_table_statement += f"    {h} {column_types[i]}"
                if h.lower() == '"id"':
                    create_table_statement += " PRIMARY KEY"
                if i < len(header) - 1:
                    create_table_statement += ","
                create_table_statement += "\n"
            create_table_statement += ");\n"


            with open(sql_path, 'w', encoding='utf-8') as sql_file:
                sql_file.write(create_table_statement)
                
                insert_prefix = f'INSERT INTO {table_name} ({", ".join(quoted_header)}) VALUES\n'
                
                values_list = []
                for row in csv_reader:
                    values = []
                    for i, value in enumerate(row):
                        if value == 'NULL' or value == '':
                            values.append('NULL')
                        elif column_types[i].startswith('DECIMAL') or column_types[i] == 'INTEGER':
                            cleaned_value = value.replace(',', '.').strip() # Replace comma with a period for decimals
                            try:
                                float(cleaned_value) # check if it's a number
                                values.append(cleaned_value)
                            except ValueError:
                                values.append('NULL') # If not a number, insert NULL
                        else:
                            escaped_value = value.replace("'", "''")
                            values.append(f"'{escaped_value}'")
                    
                    values_list.append(f"({', '.join(values)})")

                # Batch inserts in groups of 1000 for better performance
                for i in range(0, len(values_list), 1000):
                    batch = values_list[i:i+1000]
                    sql_file.write(f"{insert_prefix}{', \n'.join(batch)};\n\n")
        print(f"Successfully generated {sql_path}")
    except Exception as e:
        print(f"An error occurred while processing {csv_path}: {e}")

if __name__ == "__main__":
    output_dir = os.path.join('docker-compose', 'changelog', 'changes', 'sql')
    os.makedirs(output_dir, exist_ok=True)

    schema = 'target2'
    
    csv_files = glob.glob('*.csv')
    for csv_file in csv_files:
        sql_file_name = os.path.splitext(os.path.basename(csv_file))[0] + '.sql'
        sql_path = os.path.join(output_dir, sql_file_name)
        generate_sql_from_csv(csv_file, sql_path, schema_name=schema)
