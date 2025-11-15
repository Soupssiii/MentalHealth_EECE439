# Mental Health Support Application

A Streamlit-based application that provides mental health assessments and academic accommodations.

## Dockerizing the Application

### Prerequisites
- Docker and Docker Compose installed on your system
- OpenAI API key for the chatbot functionality

### Setup

1. **Create a .env file**
   
   Create a `.env` file in the project root with the following content:
   ```
   # OpenAI API key
   OPENAI_API_KEY=your_openai_api_key_here
   
   # Email configuration for accommodation letters
   EMAIL_ADDRESS=your_email_here
   EMAIL_PASSWORD=your_app_password_here
   ```
   Replace the placeholder values with your actual credentials.

2. **Build and run with Docker Compose**
   
   ```bash
   docker-compose up -d
   ```
   
   This will:
   - Build the Docker image
   - Start the container in detached mode
   - Map port 8501 so you can access the app in your browser

3. **Access the application**
   
   Open your browser and go to:
   ```
   http://localhost:8501
   ```

### Managing the Docker Container

- **Stop the container**
  ```bash
  docker-compose down
  ```

- **View logs**
  ```bash
  docker-compose logs -f
  ```

- **Rebuild the container** (after making changes)
  ```bash
  docker-compose up -d --build
  ```

## Development

If you need to make changes to the application:

1. Modify the files as needed
2. Rebuild the Docker container using `docker-compose up -d --build`
3. Access the application at http://localhost:8501