# Smart QA Automation Engine - Java Services

This directory contains the Java microservice for the Smart QA Automation Engine. The Java service is built using Spring Boot and is responsible for handling specific functionalities related to the overall project.

## Setup Instructions

1. **Prerequisites**:
   - Ensure you have Java Development Kit (JDK) installed (version 11 or higher).
   - Install Apache Maven for dependency management.

2. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd smart-qa-automation-engine/backend/java-services
   ```

3. **Build the Project**:
   Use Maven to build the project:
   ```bash
   mvn clean install
   ```

4. **Run the Application**:
   You can run the application using the following command:
   ```bash
   mvn spring-boot:run
   ```

## Usage Guidelines

- The Java service exposes REST APIs that can be consumed by the Django API or other microservices.
- Refer to the API documentation for details on available endpoints and their usage.

## Directory Structure

- `src/main/java/com/smartqa/Application.java`: Main entry point for the Spring Boot application.
- `pom.xml`: Maven configuration file for managing dependencies and build settings.

For further information, please refer to the main project documentation located in the root directory.