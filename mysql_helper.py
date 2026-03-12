import mysql.connector

class MYSQL_connection:
    def __init__(self, host, user, password, database):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        self.cursor = self.conn.cursor()

    # Create table
    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS predictions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            age INT,
            hypertension INT,
            heart_disease INT,
            smoking INT,
            bmi FLOAT,
            hba1c FLOAT,
            glucose INT,
            result VARCHAR(20),
            probability FLOAT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        self.cursor.execute(query)
        self.conn.commit()

    # Insert prediction
    def insert_prediction(
        self,
        age, hypertension, heart_disease, smoking,
        bmi, hba1c, glucose, result, probability
    ):
        query = """
        INSERT INTO predictions
        (age, hypertension, heart_disease, smoking, bmi, hba1c, glucose, result, probability)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        self.cursor.execute(
            query,
            (age, hypertension, heart_disease, smoking, bmi, hba1c, glucose, result, probability)
        )
        self.conn.commit()
        print("✅ Prediction inserted successfully")
