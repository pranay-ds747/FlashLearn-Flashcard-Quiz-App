# FlashLearn – Flashcard Quiz App

FlashLearn is a simple web application I developed using Python and Django. It helps students create flashcards, learn new topics, and test their knowledge through quizzes.

I built this project as part of my CodeAlpha internship task.

![FlashLearn Homepage](flashlearn-home.png)
## Features

- Add flashcards with questions and answers.
- Organize flashcards using categories.
- Search and filter flashcards.
- Take quizzes based on saved flashcards.
- View quiz scores and feedback.
- Check previous quiz results in Quiz History.
- Update student profile details.
- View quiz statistics on the dashboard.

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite

## Project Structure

```text
FlashLearn/
│
├── config/
├── quizapp/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

## How to Run the Project

1. Clone this repository:

```bash
git clone https://github.com/pranay-ds747/FlashLearn-Flashcard-Quiz-App.git
```

2. Open the project folder:

```bash
cd FlashLearn-Flashcard-Quiz-App
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

5. Install Django:

```bash
pip install django
```

6. Apply database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open this address in your browser:

```text
http://127.0.0.1:8000/
```

## What I Learned

While developing this project, I got practical experience with:

- Building web applications using Django.
- Creating models and working with databases.
- Handling forms and user input.
- Connecting frontend pages with backend functionality.
- Implementing quiz logic and storing results.
- Working with Django templates and URLs.

## Future Improvements

- Add user registration and login.
- Allow users to create their own flashcard collections.
- Add more quiz options.
- Improve the overall user experience.

## Developer

**Pranay Goud**

GitHub: https://github.com/pranay-ds747

---

*Developed as part of CodeAlpha Internship – Task 1.*
