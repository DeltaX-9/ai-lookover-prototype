# Step 1: Use an official lightweight Python image as the base image
FROM python:3.10-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy the requirements file to the working directory
COPY requirements.txt .

# Step 4: Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the entire app into the container
COPY . .

# Step 6: Set the environment variable to avoid Streamlit's "headless mode" warning
ENV STREAMLIT_ENV=true

# Step 7: Expose the port that Streamlit runs on
EXPOSE 8501

# Step 8: Define the entry point command to run the Streamlit app
# CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.enableCORS=false"]


ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.enableXsrfProtection=false", "--server.enableCORS=false"]
