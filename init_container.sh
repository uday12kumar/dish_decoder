#!/bin/sh

# Wait for postgres to be ready
echo "Waiting for PostgreSQL..."
while ! nc -z $POSTGRES_HOST 5432; do
    sleep 0.1
done
echo "PostgreSQL started"

# Run migrations
echo "Running migrations..."
python manage.py migrate

# Create superuser if DJANGO_SUPERUSER_* environment variables are set
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_EMAIL" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    echo "Creating superuser..."
    python manage.py createsuperuser --noinput
fi

# Start Gunicorn
echo "Starting Gunicorn..."
gunicorn dish_decoder.wsgi:application --bind 0.0.0.0:80 --workers 4
