# Use the official Python image as the base image
FROM python:3.12.4-alpine

# Install the required system packages for Python and Flask
RUN apk update && \
    apk add --no-cache gcc musl-dev libffi-dev python3-dev

# Set the working directory to /app
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . .

# Expose port 5000 for the Flask application
EXPOSE 5000

# Set the environment variable for Flask
ENV FLASK_APP=app.py

# Start the Flask application
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
