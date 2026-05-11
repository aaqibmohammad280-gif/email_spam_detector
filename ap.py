import streamlit as st
import pickle
import nltk
nltk.download('punkt')
nltk.download('stopwords')
import string
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
ps= PorterStemmer()

mnb= pickle.load(open("mnb.pickle","rb"))
cv= pickle.load(open("cv.pickle","rb"))
st.title("EMAIL SPAM DETECTOR")
def transform_text(text):
    text= text.lower()
    text = nltk.word_tokenize(text)
    y =[]
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()
    for  i in text:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)

input_text = st.text_area("Enter your email here")

if st.button("PREDICT"):
    input_text = transform_text(input_text)
    vector = cv.transform([input_text])
    prediction = mnb.predict(vector)[0]

    if prediction == 0:
        st.write("Email spam not detected")
    else:
        st.write("Email spam detected")