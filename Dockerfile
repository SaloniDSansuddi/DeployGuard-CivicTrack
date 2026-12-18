
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy dependency list
COPY requirements.txt .

# Install Flask dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application files
COPY . .

# Make port 5000 available
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
