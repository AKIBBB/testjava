
AI Resume Analyzer (Spring Boot + Python + React)

1. Run PostgreSQL on port 5432 with DB name: resume_db
2. Start NLP service:
   cd nlp-service
   pip install -r requirements.txt
   python app.py

3. Start Spring Boot backend:
   cd backend
   mvn spring-boot:run

4. Start frontend:
   cd frontend
   npm install
   npm start

Open http://localhost:3000 in browser.
