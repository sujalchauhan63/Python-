import datetime
import pytz

# Function to display the current time in different time zones

def display_timezones():
    # Define a list of time zones
    time_zones = ['UTC', 'US/Eastern', 'US/Central', 'US/Mountain', 'US/Pacific', 'Europe/London', 'Europe/Berlin', 'Asia/Kolkata', 'Asia/Tokyo']
    current_time = datetime.datetime.now()

    print("Current Time in Different Time Zones:")
    for zone in time_zones:
        tz = pytz.timezone(zone)
        time_in_zone = current_time.astimezone(tz)
        print(f"{zone}: {time_in_zone.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == '__main__':
    display_timezones()