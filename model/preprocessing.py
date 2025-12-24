import re
# import nltk
# from nltk.corpus import stopwords
# from nltk.stem import WordNetLemmatizer
#
# # Ensure NLTK data is downloaded
# import os
# # Ensure NLTK data path
# # nltk.data.path.append(os.path.join(os.path.dirname(__file__), '..', 'nltk_data'))
#
# # nltk.download('stopwords')
# # nltk.download('wordnet')
#
# # stop_words = set(stopwords.words('english'))
# # lemmatizer = WordNetLemmatizer()

def clean_text(text):
    if not isinstance(text, str):
        return ""
    
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Lowercase
    text = text.lower()
    
    # Simple tokenization by split
    return text.strip()

