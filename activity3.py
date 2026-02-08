import random
from datetime import datetime, timedelta

def random_date(start,end):
    delta= end-start
    randomdays=random.randint(0, delta.days)
    return start + timedelta(days=randomdays)

start = datetime(2000, 1, 1)
end = datetime(2026,12,31)

print(random_date(start, end).strftime("%d-%m-%Y"))