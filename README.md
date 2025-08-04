# Dish Decoder - Food Agent Application

A Django-based food analysis application that uses AI agents to simulate conversations about food preferences and classify users as vegan/vegetarian or non-vegetarian.

## Features

- **AI-Powered Simulations**: Uses OpenAI GPT-4 to simulate conversations between food agents and users
- **Food Classification**: Automatically determines if users are vegan/vegetarian based on their food preferences
- **Django REST API**: Provides API endpoints for accessing user and food data
- **Azure Deployment**: Containerized application deployed on Azure App Service
- **PostgreSQL Database**: Stores user profiles, food items, and conversation data

## Live Application

The application is deployed and running at: **https://dish-decoder.azurewebsites.net**

### Available Endpoints

- `/` - Home page with navigation links
- `/admin/` - Django admin panel
- `/vegan-users/` - API endpoint to get all vegan users with their dishes

## Local Development Setup

### Prerequisites

- Python 3.12+
- Docker (optional, for containerized development)
- PostgreSQL (or use Docker for database)
- OpenAI API Key

### Environment Variables

Create a `.env` file in the root directory with the following variables:

```bash
# Database Configuration
POSTGRES_DB=dish-decoder-db
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=localhost  # or your database host
POSTGRES_PORT=5432

# Django Configuration
DJANGO_SECRET_KEY="your-secret-key-here"
DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=admin@example.com
DJANGO_SUPERUSER_PASSWORD="your-admin-password"
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
DEBUG=True

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key-here

# Azure Configuration (for deployment)
REGISTRY_NAME=dishdecoder
IMAGE_NAME=dish_decoder-web
IMAGE_TAG=latest
RESOURCE_GROUP=dish-decoder-rg
APP_SERVICE_PLAN=dish-decoder-plan
LOCATION=francecentral
DB_SERVER_NAME=dish-decoder-db
WEBAPP_NAME=dish-decoder
```

### Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/uday12kumar/dish_decoder.git
   cd dish_decoder
   ```

2. **Install dependencies**
   ```bash
   pip install -e .
   ```

3. **Set up the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://localhost:8000`

## Running Simulations

### Single Simulation
Run a single food preference simulation:
```bash
python manage.py simulation
```

### Multiple Simulations
Run 100 simulations using the provided script:
```bash
chmod +x run_simulations.sh
./run_simulations.sh
```

The script will:
- Create 100 simulated users
- Generate conversations about food preferences
- Classify users as vegan/vegetarian or non-vegetarian
- Store all data in the database

## Docker Development

### Build and run locally
```bash
docker build -t dish-decoder .
docker run -p 8000:8000 --env-file .env dish-decoder
```

### Using Docker Compose
```bash
docker-compose up -d
```

## Azure Deployment

### Prerequisites
- Azure CLI installed and logged in
- Azure subscription with necessary permissions

### Deploy to Azure
1. **Set up environment variables** (see `.env` example above)

2. **Run the deployment script**
   ```bash
   chmod +x simple-deploy.sh
   ./simple-deploy.sh
   ```

## API Usage

### Get All Vegan Users
```bash
curl https://dish-decoder.azurewebsites.net/vegan-users/
```

### Admin Panel
Access the Django admin at `/admin/` to:
- View and manage simulated users
- Browse food items and classifications
- Review conversation logs