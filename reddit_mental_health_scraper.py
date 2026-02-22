# Step 1: Import required libraries
import praw #python Reddit Api wrapper
import pandas as pd
import time
from datetime import datetime

# Step 2: Initialize Reddit API credentials
reddit = praw.Reddit(
    client_id="qt4iQMRRXhbaq2pSCMoKzA",
    client_secret="Ux8ZxfSsx8kiAq5VYvJFY0iJKRjWiA",
    user_agent="mental_health_scraper by u/Majestic-Building-37"
)

# Step 3: List of subreddits to scrape
subreddits = {
    # 🧠 Supportive & emotional communities
    "KindVoice": "supportive",
    "offmychest": "supportive",
    "TrueOffMyChest": "supportive",

    # 🩺 Clinical / mental health focused
    "mentalhealth": "clinical",
    "depression": "clinical",
    "Anxiety": "clinical",
    "OCD": "clinical",
    "ADHD": "clinical",
    "ptsd": "clinical",

    # 💪 Motivational & recovery-oriented
    "decidingtobebetter": "motivational",
    "GetDisciplined": "motivational",
    "selfimprovement": "motivational"
}

# Step 4: Create empty list to store all posts
all_posts = []

# Step 5: Loop through each subreddit
for sub in subreddits:
    print(f"Fetching posts from r/{sub}...")
    subreddit = reddit.subreddit(sub)
    
    # Step 6: Loop through posts (limit 50 per subreddit to avoid blocking)
    for post in subreddit.hot(limit=990):
        
       
        # Step 8: Append post details to list
        all_posts.append({
            "post_id": post.id,
            "subreddit": sub,
            "title": post.title,
            "text": post.selftext,
            "author": str(post.author),
            "author_flair": post.author_flair_text,
            "score": post.score,
            "upvote_ratio": post.upvote_ratio,
            "num_comments": post.num_comments,
            "num_crossposts": post.num_crossposts,
            "created_utc": post.created_utc,
            "created_time": datetime.fromtimestamp(post.created_utc),
            "url": post.url,
            "is_self": post.is_self,
            "over_18": post.over_18,
            "stickied": post.stickied,
            "locked": post.locked
        })
        
        # Step 9: Short delay to avoid Reddit rate-limits
        time.sleep(0.5)
    
    print(f"Collected {len(all_posts)} posts so far.")

# Step 10: Convert list to DataFrame
df = pd.DataFrame(all_posts)

# Step 11: Save DataFrame to CSV
df.to_csv("mental_health.csv", index=False)
print(f"✅ Saved {df.shape[0]} posts with {df.shape[1]} columns")
