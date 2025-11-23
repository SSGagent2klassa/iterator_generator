from datetime import datetime, timedelta

class Movie:
    def __init__(self, title, schedule):
        self.title = title
        self.dt = schedule

    def schedule(self):
        for period in self.dt:
            start, stop = period
            while start <= stop:
                yield start
                start += timedelta(days=1)
movie = Movie("Shrek",[
    (datetime(2024, 11, 1), datetime(2024, 11, 7)),
    (datetime(2024, 12, 15), datetime(2024, 12, 31))
])
for schedule in movie.schedule():
    print(schedule)
    
    