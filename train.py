"""Social Media Analytics"""
import pandas as pd, numpy as np
import re

class SocialMediaGenerator:
    @staticmethod
    def generate_posts(n=5000):
        np.random.seed(42)
        sentiments_text = {
            'positive': ['amazing', 'love', 'great', 'awesome', 'best', 'fantastic'],
            'negative': ['hate', 'bad', 'terrible', 'awful', 'worst', 'horrible'],
            'neutral': ['today', 'just', 'really', 'new', 'check', 'look']
        }
        
        hashtags = ['#AI', '#Python', '#DataScience', '#Tech', '#ML', '#NLP', '#Cloud']
        
        data = []
        for i in range(n):
            sentiment = np.random.choice(['positive', 'negative', 'neutral'], p=[0.4, 0.2, 0.4])
            text = f"Check out this {np.random.choice(sentiments_text[sentiment])} content {np.random.choice(hashtags)}"
            
            likes = np.random.poisson(100)
            shares = np.random.poisson(20)
            if sentiment == 'positive': likes *= 2
            
            data.append({
                'post_id': f'POST_{i:06d}',
                'text': text,
                'likes': likes,
                'shares': shares,
                'comments': np.random.poisson(30),
                'sentiment': sentiment,
                'timestamp': pd.Timestamp.now() - pd.Timedelta(hours=np.random.randint(0, 720))
            })
        
        return pd.DataFrame(data)

df = SocialMediaGenerator.generate_posts()
df.to_csv('data/posts.csv', index=False)

print(f"📱 Social Media Analytics")
print(f"✓ Generated {len(df)} posts")
print(f"✓ Sentiment Distribution:")
print(df['sentiment'].value_counts())
print(f"✓ Avg Engagement: {(df['likes'] + df['shares'] + df['comments']).mean():.1f}")
