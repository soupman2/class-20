def print_kolkata_time():
    from datetime import datetime 
    from zoneinfo import ZoneInfo
    import time
    tz=ZoneInfo("Asia/Kolkata")
    while True:
        print(
        datetime.now(tz).strftime("Kolkata time: %d-%m-%Y %I:%M:%S %p "), end="\r", flush=True)
        time.sleep(1)

print_kolkata_time()
