import pandas as pd
import re

url = "https://raw.githubusercontent.com/dair-ai/emotion_dataset/master/data/text_emotion.csv"

dataset = pd.read_csv(url)