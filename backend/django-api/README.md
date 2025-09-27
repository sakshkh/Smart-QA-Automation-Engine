# Smart QA Automation Engine - Django API

## Overview
The Django API is a crucial component of the Smart QA Automation Engine project. It serves as the backend service that handles requests, processes data, and interacts with the database.

## Setup Instructions
1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd smart-qa-automation-engine/backend/django-api
   ```

2. **Create a Virtual Environment**
   It is recommended to create a virtual environment to manage dependencies.
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Dependencies**
   Install the required packages using pip.
   ```bash
   pip install -r requirements.txt
   ```

4. **Database Setup**
   The project uses SQLite as the database. You can initialize the database by running:
   ```bash
   python manage.py migrate
   ```

5. **Run the Development Server**
   Start the Django development server to test the API.
   ```bash
   python manage.py runserver
   ```

## Usage Guidelines
- The API endpoints are defined in the `api/urls.py` file.
- You can access the API documentation (if available) to understand the endpoints and their usage.
- Ensure that the database is properly configured in `smartqa/settings.py`.

## Additional Information
For more details on the project structure and other components, refer to the main README file located in the root directory of the project.