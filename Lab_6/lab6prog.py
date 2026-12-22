import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def load_users_data():
    users_tree = ET.parse("users.xml")
    users = []

    for user_elem in users_tree.getroot().findall("user"):
        user = {
            "user_id": int(user_elem.find("user_id").text),
            "name": user_elem.find("name").text,
            "age": int(user_elem.find("age").text),
            "weight": int(user_elem.find("weight").text),
            "fitness_level": user_elem.find("fitness_level").text,
            "workouts": []
        }

        users.append(user)

    return users


def load_workouts_data():
    workouts_tree = ET.parse("workouts.xml")
    workouts = []

    for workout_elem in workouts_tree.getroot().findall("workout"):
        workout = {
            "workout_id": int(workout_elem.find("workout_id").text),
            "user_id": int(workout_elem.find("user_id").text),
            "date": workout_elem.find("date").text,
            "type": workout_elem.find("type").text,
            "duration": int(workout_elem.find("duration").text),
            "distance": float(workout_elem.find("distance").text),
            "calories": int(workout_elem.find("calories").text),
            "avg_heart_rate": int(workout_elem.find("avg_heart_rate").text),
            "intensity": workout_elem.find("intensity").text
        }

        workouts.append(workout)

    return workouts


def get_stats(users, workouts):
    total_calories = sum(workout["calories"] for workout in workouts)
    total_duration = sum(workout["duration"] for workout in workouts)
    total_distance = sum(workout["distance"] for workout in workouts)

    print("\nОБЩАЯ СТАТИСТИКА")
    print("===========================")
    print("Всего тренировок:", len(workouts))
    print("Всего пользователей:", len(users))
    print("Сожжено калорий:", total_calories)
    print("Общее время:", round(total_duration / 60, 1), "часов")
    print("Пройдено дистанции:", round(total_distance, 1), "км")