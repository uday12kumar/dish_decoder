#!/bin/bash

# Script to run the simulation command 100 times
# This will create 100 simulated users and conversations

echo "Starting 99 simulation runs..."
echo "Started at: $(date)"

# Counter for tracking progress
count=1

# Run the simulation 100 times
for i in {1..100}; do
    echo "Running simulation $i/100..."
    
    # Run the Django management command
    python manage.py simulation
    
    # Check if the command was successful
    if [ $? -eq 0 ]; then
        echo "Simulation $i completed successfully"
    else
        echo "Simulation $i failed"
        echo "Stopping execution due to error"
        exit 1
    fi
    
    # Add a small delay to avoid overwhelming the system
    sleep 10
    
    # Progress indicator every 10 runs
    if [ $((i % 10)) -eq 0 ]; then
        echo "Progress: $i/99 simulations completed"
    fi
done

echo "All 100 simulations completed successfully!"
echo "Finished at: $(date)"
