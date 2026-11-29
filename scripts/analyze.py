import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

# Maybe add titles of movies not in our research? 
MOVIES = [
    "You Can See Everything",
    "Whalefall",
    "Sense and Sensibility"
]

# maybe check compositions work: "'d've": " would have",
# replace contractions by their expansions, remember to keep a white space at the front
# goes from specific cases to more general ones, sorted alphabetically
# based on https://en.wikipedia.org/wiki/Wikipedia:List_of_English_contractions
CONTRACTIONS_DICT = {
    "a'ight": " alright",
    "aight": " alright",
    "cause": " because",
    "cuz": " because",
    "can't": " cannot",
    "cant": " cannot",
    "c'mon": " come on",
    "cmon": " come on",
    "coulda": " could have",
    "cuppa": " cup of",
    "dunno": " do not know",
    "finna": " fixing to",
    "gonna": " going to",
    "gotta": " got to",
    "gimme": " give me",
    "hafta": " have to",
    "helluva": " hell of a",
    "howdy": " how do you do",
    "imma": " i am about to",
    "ain't": " is not",
    "aint": " is not",
    "kinda": " kind of",
    "lemme": " let me",
    "let's": " let us",
    "ma'am": " madam",
    "o'clock": " of the clock",
    "oclock": " of the clock",
    "shoulda": " should have",
    "wanna": " want to",
    "won't": " will not",
    "wont": " will not",
    "woulda": " would have",
    "yessir": " yes sir",
    "y'all": " you all",
    "yall": " you all",
    "n't": " not",
    "'m": " am",
    "'re": " are",
    "'bout": " about",
    "'ve": " have",
    "'s": " is",
    "'em": " them",
    "'ll": " will",
    "'d": " would"
}

def cleanText(data: str):
    '''
    Function to clean a specific string-based feature for every entries in a dataset.
    Used in string pre-processing ahead of tf-idf computations. 
    
    Input:
    - data: Pandas Series containing the feature to clean.

    Output:
    - Returns the resulting pandas Series after going through the cleaning process. 
    '''

    # when cleaning data, replace by a whitespace to prevent merging words together

    # remove hyperlinks (http and https)
    data = data.str.replace(r'https?:\/\/.\S+', ' ', case=False, regex=True)

    # remove hashtags (loose their meaning, otherwise we basically just get other movie names)
    data = data.str.replace(r'#\w+', ' ', case=False, regex=True)

    # remove user mentions
    data = data.str.replace(r'\s*@\w+', ' ', case=False, regex=True)

    # remove movie titles (otherwise would be in all entries)
    for title in MOVIES:
        data = data.str.replace(title, ' ', case=False)
    
    # change text to lowercase
    data = data.str.lower()

    # standardize apostrophes
    data = data.str.replace("’", "'")
    
    # expand common English contractions 
    data = data.str.replace(pat=CONTRACTIONS_DICT, case=False)
    
    # remove characters not in the alphabet (punctuations included)
    data = data.str.replace(r'[^a-zA-Z]', ' ', case=False, regex=True)
    
    # remove multi spaces (might be created during previous cleaning operations)
    data = data.str.replace(r'\s+', ' ', case=False, regex=True)
    
    # remove trailing spaces (left and right sides)
    data = data.str.strip()

    return data

# what TODO with very rare words (lapace smoothing?)

# Load annotated dataset into pandas object
df = pd.read_excel("./annotation/Validation_Phase/Final_merged_annotations.xlsx")
n = df["final_topic_code"].nunique()    # 6 different topics

# preprocess data
df["clean_text"] = cleanText(df["post_text"])

# create a column containing every word left in the associated post after preprocessing
# then create a new dataframe containing a pair for every topic code and every one of these words found in the dataset
df["word"] = df["clean_text"].str.findall(r'[a-z]+')
words = df[["final_topic_code", "word"]].explode("word").dropna()

# from the pairs, remove any word that is 2 characters or less (impossible to distil meaning from them) and
# remove stop words (words too common in the english language to carry any importance by themselves) 
words = words[(words["word"].str.len() > 2) & ~words["word"].isin(list(ENGLISH_STOP_WORDS))]

# compute the term frequency (tf) for every word of every final topic code
word_counts = words.groupby(["final_topic_code", "word"]).size().reset_index(name="tf")

# compute the inverse document frequency (idf) for every word
# idf_w = log(|total # of documents (topics)| / |# of documents (topics) containing word w|)
topics_containing_w = word_counts["word"].map(word_counts["word"].value_counts())   # compute number of topics containing each word
word_counts["idf"] = np.log(n / topics_containing_w)
word_counts["tfidf"] = word_counts["tf"] * word_counts["idf"]

# report 10 words from each category with the highest tfidf scores (most important or representative words) 
sorted_tfidf = word_counts.sort_values(["final_topic_code", "tfidf"], ascending=False).groupby("final_topic_code")
(sorted_tfidf.head(10)).to_csv("./results/sorted_tfidf.csv", index=False)
(sorted_tfidf.head(10)).to_excel("./results/sorted_tfidf.xlsx", index=False)