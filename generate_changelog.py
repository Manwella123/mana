
import json
import os
import glob

def generate_changelog():
    sql_dir = os.path.join('docker-compose', 'changelog', 'changes', 'sql')
    changelog_path = os.path.join('docker-compose', 'changelog', 'migrations', 'changelog.sql.json')
    
    sql_files = glob.glob(os.path.join(sql_dir, '*.sql'))
    
    changelog = {"databaseChangeLog": []}
    
    for sql_file in sql_files:
        base_name = os.path.splitext(os.path.basename(sql_file))[0]
        changeset_id = f"{base_name}-1"
        
        changeset = {
            "changeSet": {
                "id": changeset_id,
                "author": "p2s_admin",
                "changes": [
                    {
                        "sqlFile": {
                            "path": f"../changes/sql/{os.path.basename(sql_file)}",
                            "relativeToChangelogFile": True,
                            "splitStatements": True,
                            "stripComments": True,
                            "dbms": "postgresql"
                        }
                    }
                ]
            }
        }
        changelog["databaseChangeLog"].append(changeset)
        
    with open(changelog_path, 'w') as f:
        json.dump(changelog, f, indent=2)
        
    print(f"Successfully generated {changelog_path}")

if __name__ == "__main__":
    generate_changelog()
