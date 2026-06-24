import time

def fetch_sync_data(task_id):
    print(f"Fetching data for task {task_id} synchronously...")
    time.sleep(6)  # Simulate a delay
    return {"data": "Synchronous data", "task_id": task_id}

def main():
    print("Starting the main function...")
    start_time = time.time()
    print(fetch_sync_data(1))
    print(fetch_sync_data(2))
    print(fetch_sync_data(3))
    print(fetch_sync_data(4))
    end_time = time.time()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()