import time
from . import job_database, job_utils

def start_worker(run_once=False):
    print("Worker started, waiting for jobs...")
    while True:
        job = job_database.get_pending_job()
        if job:
            job_id, command, status, retries, max_retries, *_ = job
            print(f"\nRunning Job {job_id}: {command}")
            success = job_utils.execute_command(command)

            if success:
                job_database.update_job_status(job_id, "completed")
                print(f"Job {job_id} completed successfully.")
            else:
                job_database.increment_retry(job_id)
                if retries + 1 >= max_retries:
                    job_database.update_job_status(job_id, "dead")
                    print(f"Job {job_id} moved to Dead Letter Queue.")
                else:
                    job_utils.exponential_backoff(retries + 1)
        else:
            time.sleep(2)  # Wait before checking again

        if run_once:
            break
