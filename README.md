# Reddit Sentiment Analysis Bot

A personal/educational Reddit bot that performs sentiment analysis on comments in product review subreddits and replies with a sentiment score between 1-5.

## What It Does

- Monitors specified subreddits for product review posts
- Reads public comments under those posts
- Analyzes the sentiment of each comment using NLP (TextBlob)
- Replies with a sentiment score:

| Score | Rating | Sentiment |
|-------|--------|-----------|
| 1/5 | ⭐ | Very Negative 😠 |
| 2/5 | ⭐⭐ | Negative 😞 |
| 3/5 | ⭐⭐⭐ | Neutral 😐 |
| 4/5 | ⭐⭐⭐⭐ | Positive 😊 |
| 5/5 | ⭐⭐⭐⭐⭐ | Very Positive 😄 |

## Example Bot Reply

**Sentiment Analysis** 🤖

| Score | Rating | Sentiment |
|-------|--------|-----------| 
| 4/5 | ⭐⭐⭐⭐ | Positive 😊 |

*I am a bot that analyzes product review sentiment.*

## Project Structure

```
reddit-reply-bot/
│
├── bot.py              # main bot logic
├── sentiment.py        # sentiment analysis logic
├── config.py           # credentials & settings
├── requirements.txt    # dependencies
└── .env                # secret credentials (not committed)
```

## Tech Stack

- **Python 3.x**
- **PRAW** — Python Reddit API Wrapper
- **TextBlob** — NLP sentiment analysis
- **python-dotenv** — environment variable management

## Setup

1. Clone the repository
```
git clone https://github.com/yourusername/reddit-reply-bot.git
cd reddit-reply-bot
```

2. Install dependencies
```
python -m pip install -r requirements.txt
```

3. Download TextBlob corpora
```
python -m textblob.download_corpora
```

4. Create a `.env` file with your Reddit credentials
```
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USERNAME=your_reddit_username
REDDIT_PASSWORD=your_reddit_password
REDDIT_USER_AGENT=SmartReplyBot/0.1 by your_username
SUBREDDIT=your_target_subreddit
```

5. Run the bot
```
python bot.py
```

## Data & Privacy

- No user data is stored or shared
- No personal information is collected
- Bot only reads public comments
- All processing is done locally
- Bot identifies itself as automated in every reply

## Rate Limiting

- Respects Reddit API rate limits
- Minimum 10 second delay between replies
- Will not reply to the same comment twice

## Disclaimer

This bot is built for personal and educational purposes only. It complies with Reddit's Responsible Builder Policy and API terms of service.
