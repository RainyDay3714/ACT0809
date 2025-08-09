Features
Tweet Creation: Users can write and submit tweets.

Image Upload: Tweets can include an image.

Profanity Filter: A custom form validation prevents the use of "shit," "fuck," and "bobo."

Installation
Clone the repository:

git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name

Create and activate a virtual environment:

# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

Install the required packages:

pip install -r requirements.txt

How to Run
Apply database migrations:

python manage.py makemigrations tweets
python manage.py migrate

Start the development server:

python manage.py runserver

Open your web browser and navigate to http://127.0.0.1:8000/.

How to Create a Tweet
Open the application in your browser.

Fill in the "Tweet Content" field.

(Optional) Click "Choose File" to upload an image.

Click the "Post Tweet" button.

If the tweet content contains a prohibited word (shit, fuck, or bobo), you will see an error message. Otherwise, the tweet will be saved to the database.

.gitignore
# Python
__pycache__/
*.pyc
venv/
.venv/

# Django
db.sqlite3
.DS_Store

# PyCharm
.idea/

requirements.txt
Django>=4.2
Pillow>=9.0.0
