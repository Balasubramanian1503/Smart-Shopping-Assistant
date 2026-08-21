import re

POSITIVE_WORDS = {
    'great', 'excellent', 'amazing', 'awesome', 'best', 'good', 'love', 'loved',
    'fantastic', 'superb', 'perfect', 'worth', 'value', 'fast', 'smooth', 'durable',
    'stunning', 'top', 'satisfied', 'high quality', 'impressive', 'outstanding'
}

NEGATIVE_WORDS = {
    'bad', 'worst', 'poor', 'terrible', 'horrible', 'slow', 'heating', 'lag',
    'broken', 'useless', 'disappointed', 'defective', 'overpriced', 'battery drain',
    'waste', 'issue', 'issues', 'return', 'cheap quality', 'faulty'
}

def analyze_sentiment(text):
    """
    Analyzes sentiment of text and returns 'Positive', 'Neutral', or 'Negative'.
    """
    if not text:
        return 'Neutral'
    
    text_lower = text.lower()
    pos_count = sum(1 for w in POSITIVE_WORDS if re.search(r'\b' + re.escape(w) + r'\b', text_lower))
    neg_count = sum(1 for w in NEGATIVE_WORDS if re.search(r'\b' + re.escape(w) + r'\b', text_lower))

    if pos_count > neg_count:
        return 'Positive'
    elif neg_count > pos_count:
        return 'Negative'
    else:
        return 'Neutral'

def get_product_sentiment_summary(reviews):
    """
    Computes sentiment distribution summary for a list of reviews.
    """
    if not reviews:
        return {
            'total_reviews': 0,
            'positive_pct': 0,
            'neutral_pct': 0,
            'negative_pct': 0,
            'overall_sentiment': 'No Reviews Yet'
        }

    total = len(reviews)
    pos = sum(1 for r in reviews if (r.sentiment if hasattr(r, 'sentiment') else r.get('sentiment')) == 'Positive')
    neu = sum(1 for r in reviews if (r.sentiment if hasattr(r, 'sentiment') else r.get('sentiment')) == 'Neutral')
    neg = sum(1 for r in reviews if (r.sentiment if hasattr(r, 'sentiment') else r.get('sentiment')) == 'Negative')

    pos_pct = int(round((pos / float(total)) * 100))
    neu_pct = int(round((neu / float(total)) * 100))
    neg_pct = int(round((neg / float(total)) * 100))

    if pos_pct >= 60:
        overall = 'Mostly Positive'
    elif neg_pct >= 40:
        overall = 'Mostly Negative'
    elif pos_pct > neg_pct:
        overall = 'Favorable'
    else:
        overall = 'Mixed / Neutral'

    return {
        'total_reviews': total,
        'positive_pct': pos_pct,
        'neutral_pct': neu_pct,
        'negative_pct': neg_pct,
        'overall_sentiment': overall
    }
