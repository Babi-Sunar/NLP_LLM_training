from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

sents = [
    "The service was good, but delivery was late.",
    "The service was not good, and delivery was late."]

safe_stops = set(stopwords.words("english")) - {"not", "no", "never"}
cleaned = [" " .join([w.strip(".,!?").lower() for w in s. split()
                    if w.strip(".,!?").lower() not in safe_stops]) for s in sents]

vec = TfidfVectorizer()
df = pd.DataFrame(vec.fit_transform(cleaned).toarray(), columns=vec.get_feature_names_out(),index=["sent1", "sent2"])
print("cleaned :", cleaned)
print("\nTF-IDF Matrix: \n", df.round(3))