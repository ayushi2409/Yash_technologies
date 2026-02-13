from database import get_db_connection

def insert_meal(meal):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO nutrition_logs (food_name, calories, protein, carbs, fats) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(sql, (meal.food_name, meal.calories, meal.protein, meal.carbs, meal.fats))
        conn.commit()
    finally:
        conn.close()

def get_summary():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""SELECT IFNULL(SUM(calories),0) as cal, IFNULL(SUM(protein),0) as prot, 
                              IFNULL(SUM(carbs),0) as carb, IFNULL(SUM(fats),0) as fat 
                              FROM nutrition_logs WHERE DATE(log_date) = CURDATE()""")
            return cursor.fetchone()
    finally:
        conn.close()
