import streamlit as st
import base64
from PIL import Image
import requests
import json

# Define styles dictionary
STYLES = {
    'formal': 'This is a formal review.',
    'informal': 'This is an informal review.'
}

# Define function to generate review
def generate_review(image, style):
    # Use Groq vision model to generate review
    api_url = 'https://api.groq.com/v1/models/food-review'
    headers = {'Authorization': 'Bearer YOUR_API_KEY'}
    data = {'image': base64.b64encode(image).decode('utf-8'), 'style': style}
    response = requests.post(api_url, headers=headers, json=data)
    return response.json()['review']

# Create Streamlit app
st.title('AI Food Image Reviewer')

# File upload
image_file = st.file_uploader('Upload a food image', type=['jpg', 'png'])

# Style selection
style = st.selectbox('Select review style', list(STYLES.keys()))

# Generate review button
if st.button('Generate Review'):
    if image_file is not None:
        # Generate review
        image = Image.open(image_file)
        review = generate_review(image, style)
        st.write(review)
    else:
        st.write('Please upload an image')