import requests
import mysql.connector
import datetime
from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',  
            password='@@@@@@@@',  
            database='nomnombot_db'  
        )
        return conn
    except mysql.connector.Error as e:
        print(f"MySQL Connection Error: {e}")
        return None

def store_chat_history(query, response, ingredient=None, recipe=None):
    """Inserts query and response into MySQL database."""
    try:
        conn = connect_to_db()
        if conn is None:
            return

        cursor = conn.cursor()
        timestamp = datetime.datetime.now()

        sql_query = """
            INSERT INTO chat_history (timestamp, query, response, ingredient, recipe)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql_query, (timestamp, query, response, ingredient, recipe))
        conn.commit()

        print("Data successfully inserted into MySQL")
        cursor.close()
        conn.close()

    except mysql.connector.Error as e:
        print(f"Error inserting data into MySQL: {e}")

class ActionProvideRecipe(Action):
    def name(self) -> str:
        return "action_provide_recipe"

    def run(self, dispatcher: CollectingDispatcher, tracker, domain):
        ingredient = tracker.get_slot("ingredient")
        if not ingredient:
            dispatcher.utter_message(text="I didn't catch the ingredient. Can you repeat?")
            return []

        query_text = f"recipes using {ingredient}" 
        url = "http://localhost:8000/query"
        payload = {"query_text": query_text}
        headers = {"Content-Type": "application/json"}

        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

            recipe_list = data.get("response", "No recipes found.")  
            dispatcher.utter_message(text=f"Here are some recipes you can try: {recipe_list}. Do you want to try any?")

            store_chat_history(query_text, recipe_list, ingredient, None) 
        
        except requests.exceptions.RequestException as e:
            dispatcher.utter_message(text="I'm having trouble connecting to the recipe database.")
            print(f"Error querying RAG: {e}")

        return [SlotSet("ingredient", ingredient)]

class ActionProvideCookingMethod(Action):
    def name(self) -> str:
        return "action_provide_cooking_method"

    def run(self, dispatcher: CollectingDispatcher, tracker, domain):
        recipe = tracker.get_slot("recipe")
        if not recipe:
            dispatcher.utter_message(text="Please choose a recipe first.")
            return []

        query_text = f"cooking instructions for {recipe}"  
        url = "http://localhost:8000/query"
        payload = {"query_text": query_text}
        headers = {"Content-Type": "application/json"}

        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

            instructions = data.get("response", "No instructions found.")  
            dispatcher.utter_message(text=f"Here are the instructions for {recipe}: {instructions}")

            # Store chat history
            store_chat_history(query_text, instructions, None, recipe)  
        
        except requests.exceptions.RequestException as e:
            dispatcher.utter_message(text="I'm having trouble fetching instructions.")
            print(f"Error querying RAG: {e}")

        return [SlotSet("recipe", recipe)]

class ActionResetSlots(Action):
    def name(self) -> str:
        return "action_reset_slots"

    def run(self, dispatcher: CollectingDispatcher, tracker, domain):
        return [SlotSet("ingredient", None), SlotSet("recipe", None)]