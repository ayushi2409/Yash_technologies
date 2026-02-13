import streamlit as st
import tensorflow as tf
import pickle
from src.predictor import predict_next_word

st.set_page_config(page_title="Next Word Predictor", page_icon="🔮")
st.title("🔮 Next Word Predictor")

# Load model and tokenizer
@st.cache_resource
def load_resources():
    model = tf.keras.models.load_model('models/lstm_model.h5')
    with open('models/tokenizer.pickle', 'rb') as handle:
        tokenizer = pickle.load(handle)
    return model, tokenizer

model, tokenizer = load_resources()

input_text = st.text_input("Enter your phrase:", "The quick brown")

if st.button("Predict Next Word"):
    if input_text:
        # Note: max_sequence_len must match your training length
        prediction = predict_next_word(model, tokenizer, input_text, 20)
        st.success(f"Suggested next word: **{prediction}**")
    else:
        st.warning("Please enter some text first!")



# import streamlit as st
# from src.predictor import predict_next_word

# st.set_page_config(page_title="Next Word Predictor", layout="centered")
# st.title("🧠 Next Word Predictor (LSTM)")
# st.write("Type a sentence and I will predict the next word 😊")

# text = st.text_input("Enter your sentence:")

# if st.button("Predict"):
#     if text.strip() == "":
#         st.warning("Please enter some text first!")
#     else:
#         next_word = predict_next_word(text)
#         st.success(f"👉 Predicted Next Word: **{next_word}**")