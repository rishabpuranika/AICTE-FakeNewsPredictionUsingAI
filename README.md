# FakeNewsPrediction

## Table of Contents 
1. [Fake News Detection System](#fake-news-detection-system)
2. [Features](#features)
3. [File Structure](#file-structure)
4. [Installing Required Packages](#installing-required-packages)
5. [Dataset](#dataset)
6. [Usage](#usage)
7. [Run the application](#run-the-application)
8. [Project Overview](#project-overview)
9. [License](#license)

## Fake News Detection System <a name="fake-news-detection-system"></a>
A Python-based application to detect fake news using Natural Language Processing (NLP) and machine learning techniques. This project uses logistic regression on TF-IDF vectorized text data to predict whether a given news article is real or fake. The application is built with Streamlit for a web interface and relies on scikit-learn for machine learning.

## Features <a name="features"></a>
- Data Preprocessing: Cleans, stems, and vectorizes text data.
- Fake News Detection: Predicts if the news is real or fake using a logistic regression model.
- Interactive Web Interface: Uses Streamlit for a simple and user-friendly web application.

## File Structure <a name="file-structure"></a>
- app.py: Main application file using Streamlit and an LLM for fake news detection.
- llm_analyzer.py: Contains the logic for analyzing news articles using OpenRouter API.
- requirements.txt: List of Python dependencies.

## Installing Required Packages <a name="installing-required-packages"></a>
- Install the required packages by running:
```bash
pip install -r requirements.txt
```

## Dataset <a name="dataset"></a>
The previous version used a dataset for training a local model. This version uses an LLM and does not strictly require a local dataset for functionality, but you may use `train.csv` for testing examples.

## Usage <a name="usage"></a>
- Ensure you have your `OPENROUTER_API_KEY` set in a `.env` file.
- Navigate to the project directory.

### Run the application <a name="run-the-application"></a>
```bash
streamlit run app.py
```
- Input News Article: Paste the text or title of a news article to analyze its credibility.

## Project Overview <a name="project-overview"></a>
1. **app.py**:
   - The main Streamlit interface.
   - Handles user input and displays analysis results (Credibility Score, Classification, Summary, Key Facts).
2. **llm_analyzer.py**:
   - INTERFACE to the LLM (OpenRouter).
   - Prompts the model to analyze the text and returns structured JSON.

## License <a name="license"></a>
This project is licensed under the MIT License .See the [LICENSE](LICENSE) file for details.