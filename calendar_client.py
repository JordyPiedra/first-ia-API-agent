from google.oauth2 import service_account
from googleapiclient.discovery import build
import datetime

SERVICE_ACCOUNT_FILE = "credentials.json"
SCOPES = ['https://www.googleapis.com/auth/calendar']

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)
CALENDAR_ID = 'elbanquitofamiliar@gmail.com'

service = build('calendar', 'v3', credentials=credentials)

def get_upcoming_events(max_results=10):
    now = datetime.datetime.utcnow().isoformat() + 'Z'
    events_result = service.events().list(
        calendarId=CALENDAR_ID, timeMin=now,
        maxResults=max_results, singleEvents=True,
        orderBy='startTime'
    ).execute()
    events = events_result.get('items', [])
    return [
        {
            "start": e['start'].get('dateTime', e['start'].get('date')),
            "summary": e.get('summary', 'Sin título')
        }
        for e in events
    ]

def create_event(title: str, start_time: str, end_time: str, description: str = ""):
    event = {
        'summary': title,
        'description': description,
        'start': {'dateTime': start_time, 'timeZone': 'America/New_York'},
        'end': {'dateTime': end_time, 'timeZone': 'America/New_York'},
    }
    created_event = service.events().insert(calendarId=CALENDAR_ID, body=event).execute()
    return created_event
