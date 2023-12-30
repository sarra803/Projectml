import numpy as np
import pickle
import streamlit as st

# Load the model and vectorizer from the file
with open('C:\\Users\pc\\Desktop\\MLProject\\my_final_model.pkl', 'rb') as file:
    loaded_model = pickle.load(file)


def main():
    st.title('Fake news Detection App')
    news = st.text_area('Enter your news here...')

    if st.button("Predict"):

        # Display result
        st.write(f"Prediction: {'Fake news' if news == 1 else 'Real news'}")
        
if __name__ == "__main__":
    main()