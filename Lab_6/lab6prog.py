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

def analyze_user_activity(users):
    users_sorted = users[:]

    for i in range(len(users_sorted)):
        for j in range(i + 1, len(users_sorted)):
            if len(users_sorted[j]["workouts"]) > len(users_sorted[i]["workouts"]):
                users_sorted[i], users_sorted[j] = users_sorted[j], users_sorted[i]

    print("\nТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")

    for i in range(min(3, len(users_sorted))):
        user = users_sorted[i]

        kalorii = 0
        vremya = 0

        for workout in user["workouts"]:
            kalorii += workout["calories"]
            vremya += workout["duration"]

        print("\n" + str(i + 1) + ". " + user["name"] +
              " (" + user["fitness_level"] + "):")
        print("Тренировок:", len(user["workouts"]))
        print("Калорий:", kalorii)
        print("Время:", round(vremya / 60, 1), "часов")


def analyze_workout_types(workouts):
    tipy = {}

    for workout in workouts:
        tip = workout["type"]

        if tip not in tipy:
            tipy[tip] = []

        tipy[tip].append(workout)

    print("\nРАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")

    for tip in tipy:
        kalorii = 0
        vremya = 0
        kolichestvo = len(tipy[tip])

        for workout in tipy[tip]:
            kalorii += workout["calories"]
            vremya += workout["duration"]

        procent = kolichestvo / len(workouts) * 100

        print("\n" + tip + ":",
              kolichestvo, "тренировок (" + str(round(procent, 1)) + "%)")
        print("Средняя длительность:", round(vremya / kolichestvo), "мин")
        print("Средние калории:", round(kalorii / kolichestvo), "ккал")


def find_user_workouts(users, user_name):
    for user in users:
        if user["name"].lower() == user_name.lower():
            return user["workouts"]

    return []


def analyze_user(user, workouts):
    kalorii = 0
    vremya = 0
    distanciya = 0
    tipy = {}

    for workout in workouts:
        kalorii += workout["calories"]
        vremya += workout["duration"]
        distanciya += workout["distance"]

        tip = workout["type"]

        if tip not in tipy:
            tipy[tip] = 0

        tipy[tip] += 1

    print("\nДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ:", user["name"])
    print("===========================================")
    print("Возраст:", user["age"], "лет, Вес:", user["weight"], "кг")
    print("Уровень:", user["fitness_level"])
    print("Тренировок:", len(workouts))
    print("Сожжено калорий:", kalorii)
    print("Общее время:", round(vremya / 60, 1), "часов")
    print("Пройдено дистанции:", round(distanciya, 1), "км")

    if len(workouts) > 0:
        print("Средние калории за тренировку:", round(kalorii / len(workouts)))

        lyubimyy_tip = ""
        maksimum = 0

        for tip in tipy:
            if tipy[tip] > maksimum:
                maksimum = tipy[tip]
                lyubimyy_tip = tip

        print("Любимый тип тренировки:", lyubimyy_tip)