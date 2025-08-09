import time


def time_now():
    current_time = time.time()
    time_struct = time.localtime(current_time)
    formatted_time = time.strftime("%d-%m-%Y %H:%M:%S", time_struct)
    return formatted_time


def write_log(message, log_file='log.txt'):
    with open(log_file, 'a') as file:
        file.write(f"{time_now()} | {message}.\n")


def end_log(log_file='log.txt'):
    with open(log_file, 'a') as file:
        file.write(f"\n")
