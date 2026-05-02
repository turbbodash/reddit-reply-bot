import praw
import time
import logging
from config import (
    REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET,
    REDDIT_USERNAME, REDDIT_PASSWORD,
    REDDIT_USER_AGENT, SUBREDDIT
)
from sentiment import format_reply

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

replied_to = set()

def connect_reddit():
    return praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        username=REDDIT_USERNAME,
        password=REDDIT_PASSWORD,
        user_agent=REDDIT_USER_AGENT
    )

def monitor_subreddit(reddit):
    subreddit = reddit.subreddit(SUBREDDIT)
    logging.info(f"Monitoring r/{SUBREDDIT} for product reviews...")

    for post in subreddit.stream.submissions():
        logging.info(f"Found post: {post.title}")
        post.comments.replace_more(limit=0)

        for comment in post.comments.list():
            if comment.id in replied_to:
                continue
            if comment.author and comment.author.name == REDDIT_USERNAME:
                continue

            try:
                reply_text = format_reply(comment.body)
                comment.reply(reply_text)
                replied_to.add(comment.id)
                logging.info(f"Replied to comment: {comment.id}")
                time.sleep(10)  # respect rate limits
            except Exception as e:
                logging.error(f"Error replying to comment {comment.id}: {e}")
                time.sleep(30)

if __name__ == "__main__":
    reddit = connect_reddit()
    monitor_subreddit(reddit)
