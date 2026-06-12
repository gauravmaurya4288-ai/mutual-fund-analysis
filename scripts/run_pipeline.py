import subprocess

def main():

    subprocess.run(
        ["python", "scripts/data_ingestion.py"],
        check=True
    )

    subprocess.run(
        ["python", "scripts/clean_data.py"],
        check=True
    )

    subprocess.run(
        ["python", "scripts/load_sqlite.py"],
        check=True
    )

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    main()