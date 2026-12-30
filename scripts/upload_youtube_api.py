import os, sys, json
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRET = "/home/ocsic/projects/faceless-yt/client_secret.json"
TOKEN = "/home/ocsic/projects/faceless-yt/token.json"
VIDEO = "/home/ocsic/projects/faceless-yt/output/video.mp4"

def get_service():
    creds = None
    if os.path.exists(TOKEN):
        creds = Credentials.from_authorized_user_file(TOKEN, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN, "w") as f:
            f.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def upload(title, description, tags):
    youtube = get_service()
    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "tags": tags,
                "categoryId": "22"  # People & Blogs
            },
            "status": {
                "privacyStatus": "public",
                "selfDeclaredMadeForKids": False
            }
        },
        media_body=MediaFileUpload(VIDEO, chunksize=-1, resumable=True)
    )
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Uploaded {int(status.progress() * 100)}%")
    print("Upload complete! Video ID:", response["id"])

if __name__ == "__main__":
    title = sys.argv[1] if len(sys.argv) > 1 else "3 Money Saving Tips for Beginners"
    description = sys.argv[2] if len(sys.argv) > 2 else "Quick finance tips to help you save more."
    tags = sys.argv[3].split(",") if len(sys.argv) > 3 else ["money", "saving", "finance", "shorts"]
    upload(title, description, tags)
