# import os
# import tempfile
# import pandas as pd
# import numpy as np
# from flask import Flask, render_template, request
# from tensorflow.keras.models import load_model
# import speech_recognition as sr
# from tensorflow.keras.preprocessing.text import Tokenizer
# from tensorflow.keras.preprocessing.sequence import pad_sequences

# app = Flask(__name__)

# # Load the pre-trained model
# model = load_model('../models/fake_news_detection_modelF.h5')

# # Load or create your tokenizer here
# # Replace '...' with the actual code to load or create your tokenizer
# # For example, if you saved the tokenizer using pickle:
# # import pickle
# # with open('tokenizer.pickle', 'rb') as handle:
# #     tokenizer = pickle.load(handle)

# # Assuming you have a tokenizer used during training
# # You should adapt this based on how your model was trained
# tokenizer = Tokenizer()
# max_sequence_length = 100

# # Function to preprocess and predict news
# def preprocess_and_predict_text(text):
#     # Your preprocessing logic here
#     cleaned_text = text  # Replace this with your actual preprocessing logic
    
#     # Tokenize and pad the sequence
#     sequence = tokenizer.texts_to_sequences([cleaned_text])
#     padded_sequence = pad_sequences(sequence, maxlen=max_sequence_length)

#     # For demonstration purposes, let's return a random prediction
#     return np.random.choice(['True', 'Fake'])

# # Function to convert speech to text
# def speech_to_text_hindi(audio_data):
#     recognizer = sr.Recognizer()
#     try:
#         text = recognizer.recognize_google(audio_data, language='hi-IN')
#         return text
#     except sr.UnknownValueError:
#         print("Sorry, could not understand audio")
#     except sr.RequestError as e:
#         print(f"Could not request results; {e}")

# @app.route('/')
# def home():
#     return render_template('index.html', prediction=None, user_input=None)

# @app.route('/predict_text', methods=['POST'])
# def predict_text():
#     if request.method == 'POST':
#         user_input = request.form['user_input']
#         prediction = preprocess_and_predict_text(user_input)
#         return render_template('index.html', prediction=prediction, user_input=user_input)

#     return render_template('index.html', prediction=None, user_input=None)

# @app.route('/predict_audio', methods=['POST'])
# def predict_audio():
#     if request.method == 'POST':
#         # For audio input
#         audio_file = request.files['audio_data']
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
#             audio_file.save(temp_audio.name)
#             audio_data = sr.AudioFile(temp_audio.name)
#             recognizer = sr.Recognizer()
#             with audio_data as source:
#                 recognizer.adjust_for_ambient_noise(source)
#                 audio_data = recognizer.record(source, duration=120)  # Adjust the duration as needed
#             audio_text = speech_to_text_hindi(audio_data)

#         os.remove(temp_audio.name)

#         if audio_text:
#             prediction = preprocess_and_predict_text(audio_text)
#             return render_template('index.html', prediction=prediction, user_input=audio_text)

#     return render_template('index.html', prediction=None, user_input=None)

# if __name__ == '__main__':
#     app.run(debug=True)





from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import tempfile
import pandas as pd
import numpy as np
from tensorflow.keras.models import load_model
import speech_recognition as sr
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Initialize Flask application
app = Flask(__name__)

# Load the pre-trained model
model = load_model('../models/fake_news_detection_modelF.h5')

# Load or create your tokenizer here
tokenizer = Tokenizer()
max_sequence_length = 100

# Load dataset
df = pd.read_csv("../data/Sidmerged_and_shuffled_dataset.csv")

# Function to preprocess and predict news
def preprocess_and_predict_text(text):
    # Your preprocessing logic here
    cleaned_text = text  # Replace this with your actual preprocessing logic
    
    # Tokenize and pad the sequence
    sequence = tokenizer.texts_to_sequences([cleaned_text])
    padded_sequence = pad_sequences(sequence, maxlen=max_sequence_length)

    # For demonstration purposes, let's return a random prediction
    return np.random.choice(['True', 'Fake'])

# Function to convert speech to text
def speech_to_text_hindi(audio_data):
    recognizer = sr.Recognizer()
    try:
        text = recognizer.recognize_google(audio_data, language='hi-IN')
        return text
    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")

@app.route('/')
def home():
    return render_template('index.html', prediction=None, user_input=None)

@app.route('/predict_text', methods=['POST'])
def predict_text():
    if request.method == 'POST':
        user_input = request.form['user_input']
        prediction = preprocess_and_predict_text(user_input)
        return render_template('index.html', prediction=prediction, user_input=user_input)

    return render_template('index.html', prediction=None, user_input=None)

@app.route('/predict_audio', methods=['POST'])
def predict_audio():
    if request.method == 'POST':
        # For audio input
        audio_file = request.files['audio_data']
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
            audio_file.save(temp_audio.name)
            audio_data = sr.AudioFile(temp_audio.name)
            recognizer = sr.Recognizer()
            with audio_data as source:
                recognizer.adjust_for_ambient_noise(source)
                audio_data = recognizer.record(source, duration=120)  # Adjust the duration as needed
            audio_text = speech_to_text_hindi(audio_data)

        if audio_text:
            prediction = preprocess_and_predict_text(audio_text)
            return render_template('index.html', prediction=prediction, user_input=audio_text)

    return render_template('index.html', prediction=None, user_input=None)

@app.route('/predict_image', methods=['POST'])
def predict_image():
    if request.method == 'POST':
        # For image input
        image_file = request.files['image_data']
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_image:
            image_file.save(temp_image.name)
            # Now you can process the image here using Google Cloud Vision API
            # Extract text from image and predict news authenticity
            # Update this part according to your Google Cloud Vision API integration
            # For demonstration purposes, let's return a random prediction
            prediction = np.random.choice(['True', 'Fake'])
            return render_template('index.html', prediction=prediction)

    return render_template('index.html', prediction=None)

if __name__ == '__main__':
    app.run(debug=True)
