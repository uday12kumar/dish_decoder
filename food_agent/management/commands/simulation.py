import os
import asyncio
import openai
import re
import uuid
import json
from datetime import datetime
from agents import Agent, Runner
from django.core.management.base import BaseCommand
from food_agent.models import FoodItem, SimulatedUser, SimulatedConversation

openai.api_key = os.getenv('OPENAI_API_KEY')

food_agent_name = "Food Agent"

system_agent = Agent(
    name="Food System Agent",
    model="gpt-4",
    instructions="""
    You are a system agent who initiates conversations with user agents about food. Ask the user for their top 3 favorite foods and finds out if the person is vegetarian/vegan.
    """
)

user_agent = Agent(
    name="Food User Agent",
    model="gpt-4",
    instructions="You are a user agent. Answer questions as a human would and respond like different human every time. If asked about your favorite food, reply with a list of 3 favorite dishes.",
)

class Command(BaseCommand):
    help = 'Run a simple multi-agent simulation using openai-agents'

    async def determine_vegan_status(self, favorite_foods):
        prompt = f"""
            You are a helpful assistant. A user tells you their 3 favorite foods, and you must determine if the user is likely vegetarian/vegan or non-vegetarian.

            User's favorite foods: {favorite_foods}

            Respond with items and a brief reasoning, then a clear conclusion:
            - For each food, indicate if it is likely vegetarian/vegan or not.
            - 'Likely not vegan' if any food contains meat, eggs, fish or other animal products
            Be concise.
        """

        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert at identifying vegetarian/vegan diets."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=100,
            temperature=0
        )

        return response.choices[0].message.content

    async def communicate(self):
        user_id = str(uuid.uuid4())
        simulated_user = await SimulatedUser.objects.acreate(username=user_id)
        conversation_id = f"{user_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        messages = []

        initial_prompt = "What are your top 3 favourite foods?"
        print(initial_prompt)
        messages.append({'user': food_agent_name, "message": initial_prompt, "timestamp": str(datetime.now())})
        user_response = await Runner.run(user_agent, initial_prompt)
        messages.append({'user': user_id, "message": user_response.final_output, "timestamp": str(datetime.now())})
        print("-"*50)
        print(user_response.final_output)

        result = await self.determine_vegan_status(user_response.final_output)
        messages.append({'user': food_agent_name, "message": result, "timestamp": str(datetime.now())})
        print("="*50)
        print(f"system analysis: {result}")
        is_vegan_user = True

        result_list = result.split('\n')
        for dish in result_list[:3]:
            print(dish.strip())
            if dish.strip():
                dish_details = dish.split(":",1)
                dish_description = dish_details[1].strip().lower()
                is_vegan = not (
                    'not likely vegetarian/vegan' in dish_description
                    or 'not vegetarian/vegan' in dish_description
                    or 'likely not vegetarian/vegan' in dish_description
                    or 'likely not vegan/vegetarian' in dish_description
                    or 'not vegan/vegetarian' in dish_description
                    or 'not vegan' in dish_description
                    or 'not vegetarian' in dish_description
                    
                )
                if not is_vegan:
                    is_vegan_user = False
                food_item, _ = await FoodItem.objects.aget_or_create(
                    name=dish_details[0].replace("-", "").strip(),
                    defaults={
                        "description": dish_details[1].strip(),
                        "is_vegan": is_vegan
                    }                    
                )
                await simulated_user.food_items.aadd(food_item)
                messages.append({'user': food_agent_name, "message": dish.strip(), "timestamp": str(datetime.now())})

        messages_dict = {
            'conversation_id': conversation_id,
            'messages': messages
        }

        simulated_user.is_vegan = is_vegan_user
        await simulated_user.asave()

        await SimulatedConversation.objects.acreate(
            simulated_user=simulated_user,
            conversation=messages_dict
        )

    def handle(self, *args, **options):
        asyncio.run(self.communicate())

    