import scrapetube
from youtube_transcript_api import YouTubeTranscriptApi
import os
import time

# --- CONFIGURATION ---
# Replace with the UC... ID found in Step 3
CHANNEL_ID = "UCxxxxxxxxxxxxxxxxxxxxxx" 
OUTPUT_FOLDER = "company_transcripts"
# ---------------------

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

def get_transcripts():
    print(f"Connecting to channel: {CHANNEL_ID}...")
    try:
        videos = scrapetube.get_channel(CHANNEL_ID)
    except Exception as e:
        print(f"Error connecting to channel: {e}")
        return
    
    for video in videos:
        video_id = video['videoId']
        title = "".join([c for c in video['title']['runs'][0]['text'] if c.isalnum() or c in (' ', '_')]).rstrip()
        date = video.get('publishedTimeText', {}).get('simpleText', 'Unknown_Date').replace(" ", "_").replace(",", "")
        
        print(f"Processing: {title}...")
        
        try:
            # Attempts to find English (Manual), then English (Auto-generated)
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            transcript = transcript_list.find_transcript(['en', 'en-US', 'en-GB'])
            
            full_text = " ".join([t['text'] for t in transcript.fetch()])
            
            file_name = f"{date}_{title}.txt"
            with open(os.path.join(OUTPUT_FOLDER, file_name), "w", encoding="utf-8") as f:
                f.write(f"VIDEO: {title}\nURL: https://youtu.be/{video_id}\n\n{full_text}")
                
            print(f"✅ Saved: {file_name}")
            time.sleep(1.5) # Prevents IP rate-limiting
            
        except Exception:
            print(f"❌ Skipped: {title} (No English transcript available)")

if __name__ == "__main__":
    get_transcripts()
