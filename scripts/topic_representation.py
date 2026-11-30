import pandas as pd

df = pd.read_excel("./annotation/Validation_Phase/Final_merged_annotations.xlsx")

# create a csv file containing every post of a topic code
for topic in df["final_topic_code"].unique():
    temp_df = df[df["final_topic_code"] == topic]
    temp_df["post_text"].to_csv(f"./data/{topic}_posts.csv", index=False, header=False)
